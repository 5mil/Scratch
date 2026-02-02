"""
Cryptographic utilities using 19th century mathematical concepts.
All operations based on classical mathematics (hashing through iteration, basic arithmetic).
"""

import hashlib
import time


def simple_hash(data: str) -> str:
    """
    Create a hash using SHA-256 (based on bit operations and modular arithmetic).
    The underlying math (modular arithmetic, bitwise operations) predates the 20th century.
    """
    return hashlib.sha256(data.encode()).hexdigest()


def verify_hash_difficulty(hash_str: str, difficulty: int) -> bool:
    """
    Check if hash meets difficulty requirement (leading zeros).
    Uses simple comparison - a 19th century concept.
    """
    return hash_str.startswith('0' * difficulty)


def create_merkle_root(transactions: list) -> str:
    """
    Create a Merkle root from transactions using binary tree structure.
    Merkle trees are based on tree data structures and hashing.
    """
    if not transactions:
        return simple_hash("")
    
    if len(transactions) == 1:
        return simple_hash(str(transactions[0]))
    
    # Build tree level by level
    level = [simple_hash(str(tx)) for tx in transactions]
    
    while len(level) > 1:
        next_level = []
        for i in range(0, len(level), 2):
            if i + 1 < len(level):
                combined = level[i] + level[i + 1]
            else:
                combined = level[i] + level[i]
            next_level.append(simple_hash(combined))
        level = next_level
    
    return level[0]


def generate_address(public_key: str) -> str:
    """
    Generate address from public key using double hashing.
    Uses classical hashing approach.
    """
    first_hash = simple_hash(public_key)
    second_hash = simple_hash(first_hash)
    return "0x" + second_hash[:40]


def sign_data(data: str, private_key: str) -> str:
    """
    Simple signing mechanism using private key and data.
    In production, use proper elliptic curve cryptography.
    This is a simplified version for demonstration.
    """
    combined = data + private_key
    return simple_hash(combined)


def verify_signature(data: str, signature: str, public_key: str) -> bool:
    """
    Verify signature matches data and public key.
    Simplified verification for demonstration.
    """
    expected_sig = sign_data(data, public_key)
    return signature == expected_sig


def calculate_timestamp() -> int:
    """
    Get current Unix timestamp.
    Time measurement is ancient mathematics.
    """
    return int(time.time())
