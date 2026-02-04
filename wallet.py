"""
Wallet and account management system.
"""

from typing import Dict, Optional
from crypto_utils import generate_address, simple_hash


class Wallet:
    """Represents a cryptocurrency wallet."""
    
    def __init__(self, private_key: Optional[str] = None):
        """
        Initialize a wallet.
        
        Args:
            private_key: Optional private key, generates new one if not provided
        """
        if private_key is None:
            # Generate new private key from random data
            import random
            private_key = simple_hash(str(random.random() * 1000000))
        
        self.private_key = private_key
        self.public_key = simple_hash(private_key)
        self.address = generate_address(self.public_key)
    
    def sign_transaction(self, transaction_data: str) -> str:
        """
        Sign transaction data.
        
        Args:
            transaction_data: Data to sign
        
        Returns:
            Signature
        """
        from crypto_utils import sign_data
        return sign_data(transaction_data, self.private_key)
    
    def to_dict(self) -> dict:
        """Convert wallet to dictionary (without private key for security)."""
        return {
            'address': self.address,
            'public_key': self.public_key
        }
    
    def __str__(self) -> str:
        return f"Wallet[{self.address}]"


class AccountState:
    """Manages account balances and nonces."""
    
    def __init__(self):
        """Initialize account state."""
        self.balances: Dict[str, float] = {}
        self.nonces: Dict[str, int] = {}
        self.staked: Dict[str, float] = {}
    
    def get_balance(self, address: str) -> float:
        """Get account balance."""
        return self.balances.get(address, 0.0)
    
    def set_balance(self, address: str, amount: float):
        """Set account balance."""
        self.balances[address] = max(0.0, amount)
    
    def add_balance(self, address: str, amount: float):
        """Add to account balance."""
        current = self.get_balance(address)
        self.set_balance(address, current + amount)
    
    def subtract_balance(self, address: str, amount: float) -> bool:
        """
        Subtract from account balance.
        
        Returns:
            True if successful, False if insufficient funds
        """
        current = self.get_balance(address)
        if current < amount:
            return False
        self.set_balance(address, current - amount)
        return True
    
    def get_nonce(self, address: str) -> int:
        """Get account nonce."""
        return self.nonces.get(address, 0)
    
    def increment_nonce(self, address: str):
        """Increment account nonce."""
        self.nonces[address] = self.get_nonce(address) + 1
    
    def stake_coins(self, address: str, amount: float) -> bool:
        """
        Stake coins for an address.
        
        Returns:
            True if successful
        """
        if not self.subtract_balance(address, amount):
            return False
        
        current_stake = self.staked.get(address, 0.0)
        self.staked[address] = current_stake + amount
        return True
    
    def unstake_coins(self, address: str, amount: float) -> bool:
        """
        Unstake coins for an address.
        
        Returns:
            True if successful
        """
        current_stake = self.staked.get(address, 0.0)
        if current_stake < amount:
            return False
        
        self.staked[address] = current_stake - amount
        self.add_balance(address, amount)
        return True
    
    def get_staked_amount(self, address: str) -> float:
        """Get staked amount for address."""
        return self.staked.get(address, 0.0)
    
    def get_total_supply(self) -> float:
        """Get total coin supply (circulating + staked)."""
        circulating = sum(self.balances.values())
        staked = sum(self.staked.values())
        return circulating + staked
    
    def __str__(self) -> str:
        return f"AccountState: {len(self.balances)} accounts, {self.get_total_supply()} total supply"
