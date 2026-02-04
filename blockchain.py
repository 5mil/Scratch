"""
Block structure and blockchain management.
"""

from typing import List, Optional
from crypto_utils import simple_hash, create_merkle_root, calculate_timestamp
from transaction import Transaction


class Block:
    """Represents a block in the blockchain."""
    
    def __init__(self, index: int, transactions: List[Transaction], 
                 previous_hash: str, validator: str):
        """
        Initialize a block.
        
        Args:
            index: Block height/index
            transactions: List of transactions in block
            previous_hash: Hash of previous block
            validator: Address of validator who produced this block
        """
        self.index = index
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.validator = validator
        self.timestamp = calculate_timestamp()
        self.merkle_root = create_merkle_root([tx.to_dict() for tx in transactions])
        self.hash = self.calculate_hash()
    
    def calculate_hash(self) -> str:
        """Calculate block hash."""
        data = f"{self.index}{self.previous_hash}{self.merkle_root}{self.validator}{self.timestamp}"
        return simple_hash(data)
    
    def to_dict(self) -> dict:
        """Convert block to dictionary."""
        return {
            'index': self.index,
            'hash': self.hash,
            'previous_hash': self.previous_hash,
            'validator': self.validator,
            'timestamp': self.timestamp,
            'merkle_root': self.merkle_root,
            'transactions': [tx.to_dict() for tx in self.transactions]
        }
    
    def __str__(self) -> str:
        return f"Block #{self.index} [{self.hash[:8]}] by {self.validator[:8]} with {len(self.transactions)} txs"


class Blockchain:
    """The blockchain ledger."""
    
    def __init__(self):
        """Initialize blockchain with genesis block."""
        self.chain: List[Block] = []
        self.pending_transactions: List[Transaction] = []
        self.create_genesis_block()
    
    def create_genesis_block(self):
        """Create the genesis block."""
        genesis_block = Block(0, [], "0" * 64, "genesis")
        self.chain.append(genesis_block)
    
    def get_latest_block(self) -> Block:
        """Get the most recent block."""
        return self.chain[-1]
    
    def add_transaction(self, transaction: Transaction):
        """Add transaction to pending pool."""
        self.pending_transactions.append(transaction)
    
    def create_block(self, validator: str) -> Block:
        """
        Create a new block with pending transactions.
        
        Args:
            validator: Address of validator creating the block
        
        Returns:
            The newly created block
        """
        index = len(self.chain)
        previous_hash = self.get_latest_block().hash
        
        # Take pending transactions
        transactions = self.pending_transactions[:100]  # Max 100 txs per block
        self.pending_transactions = self.pending_transactions[100:]
        
        block = Block(index, transactions, previous_hash, validator)
        self.chain.append(block)
        
        return block
    
    def is_chain_valid(self) -> bool:
        """
        Validate the blockchain.
        
        Returns:
            True if chain is valid
        """
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            
            # Check if current block hash is correct
            if current_block.hash != current_block.calculate_hash():
                return False
            
            # Check if previous hash matches
            if current_block.previous_hash != previous_block.hash:
                return False
        
        return True
    
    def get_block_by_height(self, height: int) -> Optional[Block]:
        """Get block by height/index."""
        if 0 <= height < len(self.chain):
            return self.chain[height]
        return None
    
    def get_block_by_hash(self, block_hash: str) -> Optional[Block]:
        """Get block by hash."""
        for block in self.chain:
            if block.hash == block_hash:
                return block
        return None
    
    def get_chain_height(self) -> int:
        """Get current blockchain height."""
        return len(self.chain) - 1
    
    def __str__(self) -> str:
        return f"Blockchain: {len(self.chain)} blocks, {len(self.pending_transactions)} pending txs"
