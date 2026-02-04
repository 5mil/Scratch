"""
Proof of Stake consensus mechanism and validator management.
Uses probabilistic selection based on stake (classical probability theory from 19th century).
"""

import random
from typing import List, Dict, Optional
from crypto_utils import simple_hash, calculate_timestamp


class Validator:
    """Represents a validator in the Proof of Stake system."""
    
    def __init__(self, address: str, stake: float):
        """
        Initialize a validator.
        
        Args:
            address: Validator's address
            stake: Amount of coins staked
        """
        self.address = address
        self.stake = stake
        self.blocks_produced = 0
        self.last_active = calculate_timestamp()
        self.is_active = True
    
    def add_stake(self, amount: float):
        """Add stake to validator."""
        self.stake += amount
    
    def remove_stake(self, amount: float) -> bool:
        """
        Remove stake from validator.
        
        Returns:
            True if successful, False if insufficient stake
        """
        if amount > self.stake:
            return False
        self.stake -= amount
        return True
    
    def to_dict(self) -> dict:
        """Convert validator to dictionary."""
        return {
            'address': self.address,
            'stake': self.stake,
            'blocks_produced': self.blocks_produced,
            'last_active': self.last_active,
            'is_active': self.is_active
        }
    
    def __str__(self) -> str:
        return f"Validator[{self.address[:8]}]: {self.stake} staked, {self.blocks_produced} blocks"


class ProofOfStake:
    """
    Proof of Stake consensus mechanism.
    
    Validators are selected probabilistically based on their stake.
    Uses weighted random selection (based on 19th century probability theory).
    """
    
    def __init__(self, min_stake: float = 100.0):
        """
        Initialize PoS system.
        
        Args:
            min_stake: Minimum stake required to become a validator
        """
        self.validators: Dict[str, Validator] = {}
        self.min_stake = min_stake
        self.epoch_length = 100  # Blocks per epoch
        self.current_epoch = 0
    
    def register_validator(self, address: str, stake: float) -> bool:
        """
        Register a new validator.
        
        Args:
            address: Validator address
            stake: Initial stake
        
        Returns:
            True if successful, False if stake too low
        """
        if stake < self.min_stake:
            return False
        
        if address in self.validators:
            # Add to existing stake
            self.validators[address].add_stake(stake)
        else:
            # Create new validator
            self.validators[address] = Validator(address, stake)
        
        return True
    
    def unregister_validator(self, address: str) -> bool:
        """
        Unregister a validator (must wait for unbonding period).
        
        Args:
            address: Validator address
        
        Returns:
            True if successful
        """
        if address in self.validators:
            self.validators[address].is_active = False
            return True
        return False
    
    def select_validator(self, seed: str) -> Optional[str]:
        """
        Select a validator based on stake weight.
        
        Uses weighted random selection where probability is proportional to stake.
        This is based on classical probability theory (Laplace, 19th century).
        
        Args:
            seed: Random seed for selection
        
        Returns:
            Selected validator address or None
        """
        active_validators = [v for v in self.validators.values() if v.is_active and v.stake >= self.min_stake]
        
        if not active_validators:
            return None
        
        # Calculate total stake
        total_stake = sum(v.stake for v in active_validators)
        
        if total_stake == 0:
            return None
        
        # Use seed to create deterministic but pseudo-random selection
        random.seed(int(simple_hash(seed), 16) % (2**32))
        
        # Weighted random selection
        rand_value = random.random() * total_stake
        cumulative_stake = 0
        
        for validator in active_validators:
            cumulative_stake += validator.stake
            if rand_value <= cumulative_stake:
                validator.last_active = calculate_timestamp()
                validator.blocks_produced += 1
                return validator.address
        
        # Fallback to last validator
        return active_validators[-1].address
    
    def get_validator(self, address: str) -> Optional[Validator]:
        """Get validator by address."""
        return self.validators.get(address)
    
    def get_total_stake(self) -> float:
        """Get total staked amount."""
        return sum(v.stake for v in self.validators.values() if v.is_active)
    
    def slash_validator(self, address: str, amount: float):
        """
        Slash validator stake for misbehavior.
        
        Args:
            address: Validator address
            amount: Amount to slash
        """
        if address in self.validators:
            validator = self.validators[address]
            validator.remove_stake(amount)
            if validator.stake < self.min_stake:
                validator.is_active = False
    
    def __str__(self) -> str:
        active_count = sum(1 for v in self.validators.values() if v.is_active)
        return f"PoS: {active_count} active validators, {self.get_total_stake()} total stake"
