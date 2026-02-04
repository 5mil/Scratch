# ScratchCoin 🪙

A brand new Proof of Stake cryptocurrency with smart contract support, built entirely from scratch.

## Features

- **Proof of Stake Consensus**: Validators are selected probabilistically based on their stake
- **Smart Contracts**: Stack-based virtual machine for executing smart contracts
- **Fee Burning**: Transaction fees are destroyed, reducing supply over time
- **Controlled Inflation**: New coins minted per block to reward validators
- **19th Century Mathematics**: Built using only classical mathematical concepts (probability theory, arithmetic, modular operations)

## Architecture

### Core Components

1. **Blockchain** (`blockchain.py`): Block structure and chain management
2. **Consensus** (`consensus.py`): Proof of Stake validator selection and management
3. **Transactions** (`transaction.py`): Transaction types including smart contract transactions
4. **Smart Contracts** (`smart_contract.py`): Stack-based VM for contract execution
5. **Wallet** (`wallet.py`): Account management and wallet creation
6. **Economics** (`economics.py`): Fee burning and inflation mechanisms
7. **Cryptography** (`crypto_utils.py`): Hashing and signature utilities

### Economic Model

- **Fee Structure**: Low transaction fees that are burned (destroyed)
- **Inflation**: 5% annual inflation rate, distributed as block rewards
- **Staking**: Minimum 100 coins to become a validator
- **Supply**: Dynamic supply that changes based on fees burned vs. inflation

### Smart Contract VM

Simple stack-based virtual machine supporting:
- Stack operations: PUSH, POP, DUP
- Arithmetic: ADD, SUB, MUL, DIV, MOD
- Comparison: EQ, LT, GT
- Memory: STORE, LOAD
- Context: SENDER, VALUE

## Usage

### Running the Example

```bash
python example.py
```

### Creating a Wallet

```python
from wallet import Wallet

wallet = Wallet()
print(f"Address: {wallet.address}")
```

### Initializing a Node

```python
from scratchcoin import ScratchCoin

# Initialize with 1 million genesis supply
node = ScratchCoin(genesis_supply=1000000)
```

### Staking Coins

```python
# Stake coins to become a validator
node.stake_coins(address, amount=1000)
```

### Sending Transactions

```python
# Send transaction
node.send_transaction(
    sender=sender_address,
    recipient=recipient_address,
    amount=100.0,
    fee=0.5,
    signature=wallet.sign_transaction("tx_data")
)
```

### Producing Blocks

```python
# Produce a block using PoS consensus
block = node.produce_block()
```

### Deploying Smart Contracts

```python
contract_code = """
PUSH 10
PUSH 20
ADD
"""

contract_address = node.deploy_contract(
    owner=owner_address,
    code=contract_code,
    fee=5.0
)
```

## Mathematical Foundation

All cryptographic and consensus operations use mathematical concepts from the 19th century and earlier:

- **Hashing**: Based on modular arithmetic and bit operations
- **Probability**: Validator selection uses weighted random selection (Laplace probability theory)
- **Merkle Trees**: Binary tree data structure with hashing
- **Arithmetic**: Basic operations (addition, subtraction, multiplication, division, modulo)

## Design Philosophy

1. **Built from Scratch**: Not based on any existing cryptocurrency
2. **Classical Mathematics**: Only uses mathematical concepts known before 1900
3. **Python**: Chosen for its balance of capability and ease of use
4. **Minimal Complexity**: Simple, understandable implementations
5. **Economic Sustainability**: Fee burning creates deflationary pressure to balance inflation

## Development

The cryptocurrency is implemented in Python with no external blockchain dependencies. It uses only:
- Standard library modules (hashlib, random, time, typing)
- Pure Python implementations

## License

This is a demonstration/educational project for understanding cryptocurrency fundamentals.

