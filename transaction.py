"""
Transaction system with fee burning mechanism.
"""

from crypto_utils import simple_hash, calculate_timestamp
from typing import Optional


class Transaction:
    """Represents a transaction in the blockchain."""
    
    def __init__(self, sender: str, recipient: str, amount: float, 
                 fee: float, signature: str = "", nonce: int = 0):
        """
        Initialize a transaction.
        
        Args:
            sender: Address of sender
            recipient: Address of recipient
            amount: Amount to transfer
            fee: Transaction fee (will be burned)
            signature: Digital signature
            nonce: Transaction nonce for replay protection
        """
        self.sender = sender
        self.recipient = recipient
        self.amount = amount
        self.fee = fee  # Fee is burned, not given to validators
        self.signature = signature
        self.nonce = nonce
        self.timestamp = calculate_timestamp()
        self.tx_hash = self.calculate_hash()
    
    def calculate_hash(self) -> str:
        """Calculate transaction hash."""
        data = f"{self.sender}{self.recipient}{self.amount}{self.fee}{self.nonce}{self.timestamp}"
        return simple_hash(data)
    
    def to_dict(self) -> dict:
        """Convert transaction to dictionary."""
        return {
            'sender': self.sender,
            'recipient': self.recipient,
            'amount': self.amount,
            'fee': self.fee,
            'signature': self.signature,
            'nonce': self.nonce,
            'timestamp': self.timestamp,
            'tx_hash': self.tx_hash
        }
    
    def __str__(self) -> str:
        return f"TX[{self.tx_hash[:8]}]: {self.sender[:8]} -> {self.recipient[:8]} ({self.amount} coins, {self.fee} fee)"


class SmartContractTransaction(Transaction):
    """Transaction that deploys or calls a smart contract."""
    
    def __init__(self, sender: str, contract_address: str, amount: float,
                 fee: float, contract_code: str = "", function_call: str = "",
                 signature: str = "", nonce: int = 0):
        """
        Initialize a smart contract transaction.
        
        Args:
            sender: Address of sender
            contract_address: Address of contract (or empty for deployment)
            amount: Amount to send to contract
            fee: Transaction fee
            contract_code: Code to deploy (if deploying new contract)
            function_call: Function to call with parameters
            signature: Digital signature
            nonce: Transaction nonce
        """
        super().__init__(sender, contract_address, amount, fee, signature, nonce)
        self.contract_code = contract_code
        self.function_call = function_call
        self.is_deployment = bool(contract_code)
    
    def to_dict(self) -> dict:
        """Convert smart contract transaction to dictionary."""
        data = super().to_dict()
        data.update({
            'contract_code': self.contract_code,
            'function_call': self.function_call,
            'is_deployment': self.is_deployment
        })
        return data
    
    def __str__(self) -> str:
        if self.is_deployment:
            return f"CONTRACT_DEPLOY[{self.tx_hash[:8]}]: {self.sender[:8]} deploys contract"
        else:
            return f"CONTRACT_CALL[{self.tx_hash[:8]}]: {self.sender[:8]} calls {self.recipient[:8]}"
