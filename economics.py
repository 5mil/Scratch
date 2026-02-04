"""
Economics: Fee burning and inflation mechanism.
"""

from typing import Dict


class Economics:
    """
    Manages the economic model of the cryptocurrency.
    
    Features:
    - Fee burning: Transaction fees are destroyed, reducing supply
    - Inflation: New coins created per block to reward validators
    """
    
    def __init__(self, initial_inflation_rate: float = 0.05, 
                 fee_burn_rate: float = 1.0):
        """
        Initialize economics system.
        
        Args:
            initial_inflation_rate: Annual inflation rate (5% = 0.05)
            fee_burn_rate: Percentage of fees to burn (1.0 = 100%)
        """
        self.inflation_rate = initial_inflation_rate
        self.fee_burn_rate = fee_burn_rate
        self.total_fees_burned = 0.0
        self.total_coins_minted = 0.0
        self.blocks_per_year = 365 * 24 * 60 * 6  # Assuming 10 second blocks
    
    def calculate_block_reward(self, total_supply: float) -> float:
        """
        Calculate block reward based on inflation rate.
        
        Uses simple percentage calculation (19th century arithmetic).
        
        Args:
            total_supply: Current total supply of coins
        
        Returns:
            Reward for this block
        """
        # Annual inflation divided by blocks per year
        block_reward = (total_supply * self.inflation_rate) / self.blocks_per_year
        self.total_coins_minted += block_reward
        return block_reward
    
    def process_fees(self, total_fees: float) -> Dict[str, float]:
        """
        Process transaction fees.
        
        Args:
            total_fees: Total fees from block transactions
        
        Returns:
            Dictionary with burned amount and validator reward
        """
        burned = total_fees * self.fee_burn_rate
        validator_reward = total_fees * (1.0 - self.fee_burn_rate)
        
        self.total_fees_burned += burned
        
        return {
            'burned': burned,
            'validator_reward': validator_reward
        }
    
    def adjust_inflation_rate(self, new_rate: float):
        """
        Adjust inflation rate.
        
        Args:
            new_rate: New inflation rate
        """
        self.inflation_rate = max(0.0, min(1.0, new_rate))
    
    def get_net_inflation(self) -> float:
        """
        Get net inflation (minted - burned).
        
        Returns:
            Net change in supply
        """
        return self.total_coins_minted - self.total_fees_burned
    
    def get_stats(self) -> Dict[str, float]:
        """Get economic statistics."""
        return {
            'inflation_rate': self.inflation_rate,
            'fee_burn_rate': self.fee_burn_rate,
            'total_minted': self.total_coins_minted,
            'total_burned': self.total_fees_burned,
            'net_inflation': self.get_net_inflation()
        }
    
    def __str__(self) -> str:
        return f"Economics: {self.inflation_rate*100}% inflation, {self.fee_burn_rate*100}% fee burn"
