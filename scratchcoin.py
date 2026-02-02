"""
Main cryptocurrency node that coordinates all components.

This is "Scratch Coin" - a Proof of Stake cryptocurrency with smart contracts.
Built from scratch using only 19th century mathematical concepts.
"""

from typing import List, Optional, Dict
from blockchain import Blockchain, Block
from transaction import Transaction, SmartContractTransaction
from consensus import ProofOfStake
from wallet import AccountState, Wallet
from economics import Economics
from smart_contract import SmartContract, SmartContractVM
from crypto_utils import simple_hash, calculate_timestamp


class ScratchCoin:
    """
    Main cryptocurrency node.
    
    Features:
    - Proof of Stake consensus
    - Smart contract support
    - Fee burning mechanism
    - Controlled inflation
    """
    
    def __init__(self, genesis_supply: float = 1000000.0):
        """
        Initialize ScratchCoin node.
        
        Args:
            genesis_supply: Initial coin supply
        """
        self.blockchain = Blockchain()
        self.consensus = ProofOfStake(min_stake=100.0)
        self.accounts = AccountState()
        self.economics = Economics(initial_inflation_rate=0.05, fee_burn_rate=1.0)
        self.contracts: Dict[str, SmartContract] = {}
        
        # Create genesis account with initial supply
        self.genesis_address = "0x" + "0" * 40
        self.accounts.set_balance(self.genesis_address, genesis_supply)
        
        # Register genesis as initial validator to bootstrap the network
        genesis_stake = min(1000.0, genesis_supply * 0.01)  # 1% or 1000, whichever is smaller
        self.accounts.stake_coins(self.genesis_address, genesis_stake)
        self.consensus.register_validator(self.genesis_address, genesis_stake)
        
        print(f"🚀 ScratchCoin initialized with {genesis_supply} coins")
    
    def create_wallet(self) -> Wallet:
        """Create a new wallet."""
        return Wallet()
    
    def send_transaction(self, sender: str, recipient: str, amount: float, 
                        fee: float, signature: str) -> bool:
        """
        Submit a transaction.
        
        Args:
            sender: Sender address
            recipient: Recipient address
            amount: Amount to send
            fee: Transaction fee
            signature: Transaction signature
        
        Returns:
            True if transaction accepted
        """
        # Verify sender has sufficient balance
        total_needed = amount + fee
        if self.accounts.get_balance(sender) < total_needed:
            print(f"❌ Insufficient balance: need {total_needed}, have {self.accounts.get_balance(sender)}")
            return False
        
        # Create and add transaction
        nonce = self.accounts.get_nonce(sender)
        tx = Transaction(sender, recipient, amount, fee, signature, nonce)
        self.blockchain.add_transaction(tx)
        
        print(f"✅ Transaction added: {tx}")
        return True
    
    def stake_coins(self, address: str, amount: float) -> bool:
        """
        Stake coins to become a validator.
        
        Args:
            address: Staker address
            amount: Amount to stake
        
        Returns:
            True if successful
        """
        if not self.accounts.stake_coins(address, amount):
            print(f"❌ Failed to stake: insufficient balance")
            return False
        
        if not self.consensus.register_validator(address, amount):
            # Refund if registration fails
            self.accounts.unstake_coins(address, amount)
            print(f"❌ Failed to register validator: stake too low")
            return False
        
        print(f"✅ Staked {amount} coins for {address[:8]}")
        return True
    
    def produce_block(self) -> Optional[Block]:
        """
        Produce a new block using PoS consensus.
        
        Returns:
            The newly produced block or None
        """
        # Select validator based on stake
        latest_block = self.blockchain.get_latest_block()
        seed = latest_block.hash + str(calculate_timestamp())
        validator = self.consensus.select_validator(seed)
        
        if not validator:
            print("❌ No validators available")
            return None
        
        # Create block
        block = self.blockchain.create_block(validator)
        
        # Process transactions
        total_fees = 0.0
        for tx in block.transactions:
            # Deduct from sender
            if not self.accounts.subtract_balance(tx.sender, tx.amount + tx.fee):
                continue  # Skip invalid transaction
            
            # Add to recipient
            self.accounts.add_balance(tx.recipient, tx.amount)
            
            # Track fees
            total_fees += tx.fee
            
            # Increment nonce
            self.accounts.increment_nonce(tx.sender)
            
            # Handle smart contract transactions
            if isinstance(tx, SmartContractTransaction):
                self._process_contract_transaction(tx)
        
        # Process fees (burn them)
        fee_result = self.economics.process_fees(total_fees)
        # Note: fees are burned, not given to validator
        
        # Calculate and award block reward (inflation)
        total_supply = self.accounts.get_total_supply()
        block_reward = self.economics.calculate_block_reward(total_supply)
        self.accounts.add_balance(validator, block_reward)
        
        print(f"✅ Block #{block.index} produced by {validator[:8]}")
        print(f"   Transactions: {len(block.transactions)}, Fees burned: {fee_result['burned']:.4f}, Reward: {block_reward:.4f}")
        
        return block
    
    def _process_contract_transaction(self, tx: SmartContractTransaction):
        """Process a smart contract transaction."""
        if tx.is_deployment:
            # Deploy new contract
            contract_address = "0xc" + simple_hash(tx.sender + str(tx.timestamp))[:38]
            contract = SmartContract(contract_address, tx.contract_code, tx.sender)
            self.contracts[contract_address] = contract
            print(f"   📜 Contract deployed at {contract_address[:10]}")
        else:
            # Call existing contract
            if tx.recipient in self.contracts:
                contract = self.contracts[tx.recipient]
                context = {
                    'sender': tx.sender,
                    'value': tx.amount,
                    'timestamp': tx.timestamp
                }
                result = contract.execute(tx.function_call, context)
                print(f"   📜 Contract call result: {result.get('success', False)}")
    
    def deploy_contract(self, owner: str, code: str, fee: float) -> Optional[str]:
        """
        Deploy a smart contract.
        
        Args:
            owner: Contract owner address
            code: Contract code
            fee: Deployment fee
        
        Returns:
            Contract address or None
        """
        if self.accounts.get_balance(owner) < fee:
            print(f"❌ Insufficient balance for deployment")
            return None
        
        # Create deployment transaction
        nonce = self.accounts.get_nonce(owner)
        tx = SmartContractTransaction(
            sender=owner,
            contract_address="",
            amount=0,
            fee=fee,
            contract_code=code,
            signature="",
            nonce=nonce
        )
        
        self.blockchain.add_transaction(tx)
        print(f"✅ Contract deployment transaction added")
        
        # Return predicted address
        return "0xc" + simple_hash(owner + str(tx.timestamp))[:38]
    
    def get_balance(self, address: str) -> float:
        """Get account balance."""
        return self.accounts.get_balance(address)
    
    def get_status(self) -> Dict:
        """Get node status."""
        return {
            'chain_height': self.blockchain.get_chain_height(),
            'pending_transactions': len(self.blockchain.pending_transactions),
            'total_supply': self.accounts.get_total_supply(),
            'total_staked': self.consensus.get_total_stake(),
            'active_validators': len([v for v in self.consensus.validators.values() if v.is_active]),
            'economics': self.economics.get_stats()
        }
    
    def print_status(self):
        """Print node status."""
        status = self.get_status()
        print("\n" + "="*60)
        print("📊 SCRATCHCOIN STATUS")
        print("="*60)
        print(f"Chain Height:          {status['chain_height']}")
        print(f"Pending Transactions:  {status['pending_transactions']}")
        print(f"Total Supply:          {status['total_supply']:.2f}")
        print(f"Total Staked:          {status['total_staked']:.2f}")
        print(f"Active Validators:     {status['active_validators']}")
        print(f"Inflation Rate:        {status['economics']['inflation_rate']*100:.2f}%")
        print(f"Total Minted:          {status['economics']['total_minted']:.4f}")
        print(f"Total Burned:          {status['economics']['total_burned']:.4f}")
        print(f"Net Inflation:         {status['economics']['net_inflation']:.4f}")
        print("="*60 + "\n")
    
    def __str__(self) -> str:
        return f"ScratchCoin Node: {self.blockchain.get_chain_height()} blocks, {self.accounts.get_total_supply():.2f} supply"
