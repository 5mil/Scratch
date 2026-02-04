# ScratchCoin Quick Start Guide

## Installation

No installation needed! ScratchCoin uses only Python standard library.

```bash
# Python 3.7+ required
python --version
```

## Quick Start

### 1. Run the Demo

```bash
python example.py
```

This demonstrates:
- Creating wallets
- Funding accounts
- Staking to become validators
- Sending transactions
- Producing blocks
- Deploying smart contracts

### 2. Run Tests

```bash
python test_scratchcoin.py
```

Runs 8 comprehensive tests covering all features.

## Basic Usage

### Create a Node

```python
from scratchcoin import ScratchCoin

# Initialize with 1 million coin genesis supply
node = ScratchCoin(genesis_supply=1_000_000)
```

### Create Wallets

```python
from wallet import Wallet

# Create new wallet (generates private key, public key, address)
alice = Wallet()
print(f"Address: {alice.address}")

# Create wallet with specific private key
bob = Wallet(private_key="my_secret_key")
```

### Fund an Account

```python
# Send from genesis to alice
node.send_transaction(
    sender=node.genesis_address,
    recipient=alice.address,
    amount=1000.0,
    fee=1.0,
    signature="genesis_sig"
)

# Produce block to process transaction
node.produce_block()
```

### Check Balance

```python
balance = node.get_balance(alice.address)
print(f"Alice has {balance} coins")
```

### Stake Coins

```python
# Stake to become a validator (min 100 coins)
node.stake_coins(alice.address, amount=1000)

# Validator is now in the pool for block production
```

### Send Transaction

```python
# Create and sign transaction
tx_data = f"send_100_to_{bob.address}"
signature = alice.sign_transaction(tx_data)

# Submit transaction
node.send_transaction(
    sender=alice.address,
    recipient=bob.address,
    amount=100.0,
    fee=0.5,
    signature=signature
)

# Produce block to confirm
node.produce_block()
```

### Deploy Smart Contract

```python
# Simple contract code (stack-based)
contract_code = """
# Add two numbers
PUSH 10
PUSH 20
ADD
"""

# Deploy contract
contract_address = node.deploy_contract(
    owner=alice.address,
    code=contract_code,
    fee=5.0
)

# Produce block to process deployment
node.produce_block()
```

### Check Node Status

```python
# Get detailed status
status = node.get_status()
print(f"Chain height: {status['chain_height']}")
print(f"Total supply: {status['total_supply']}")
print(f"Active validators: {status['active_validators']}")

# Or print formatted status
node.print_status()
```

## Smart Contract Programming

### Basic Example

```
# Push values and add
PUSH 5
PUSH 10
ADD
# Stack now has: [15]
```

### Available Operations

**Stack Operations:**
- `PUSH <value>` - Push value onto stack
- `POP` - Remove top value
- `DUP` - Duplicate top value

**Arithmetic:**
- `ADD` - Add top two values
- `SUB` - Subtract (a - b)
- `MUL` - Multiply
- `DIV` - Divide (integer division)
- `MOD` - Modulo

**Comparison:**
- `EQ` - Equal (returns 1 or 0)
- `LT` - Less than (returns 1 or 0)
- `GT` - Greater than (returns 1 or 0)

**Memory:**
- `STORE <key>` - Store top value in memory
- `LOAD <key>` - Load value from memory

**Context:**
- `SENDER` - Get transaction sender
- `VALUE` - Get transaction value

### Example: Counter

```
# Initialize counter
PUSH 0
STORE counter

# Increment counter
LOAD counter
PUSH 1
ADD
STORE counter

# Return counter value
LOAD counter
```

### Example: Conditional Logic

```
# Check if value > 100
PUSH 100
PUSH 150
GT
# Stack: [1] (true)

# Can be used for conditional operations
```

## Economic Model

### Fee Structure

- Transaction fees are **burned** (destroyed)
- Low fees recommended: 0.5 - 5.0 coins
- Higher fees don't give priority (no fee market in demo)

### Inflation

- **5% annual inflation rate**
- Distributed as block rewards to validators
- Formula: `(total_supply × 0.05) / blocks_per_year`

### Supply Dynamics

```
Net Supply Change = Block Rewards - Fees Burned

High activity → More fees burned → Deflationary pressure
Low activity → More inflation → Inflationary pressure
```

## Consensus (Proof of Stake)

### Becoming a Validator

1. Hold at least 100 coins (minimum stake)
2. Stake coins: `node.stake_coins(address, amount)`
3. Wait for selection in block production

### Validator Selection

- Probabilistic: Higher stake = Higher chance
- Deterministic: Same seed = Same validator
- Fair: All validators get turns proportional to stake

### Example Selection Probabilities

If validators have:
- Alice: 1000 staked (50%)
- Bob: 1000 staked (50%)

Each has 50% chance of being selected per block.

## Architecture

```
Application (example.py, your code)
            ↓
Main Node (scratchcoin.py)
     ↓      ↓      ↓      ↓
Blockchain Consensus Accounts Economics
     ↓                ↓
Transaction    Smart Contracts
     ↓
Crypto Utils
```

## File Structure

```
Scratch/
├── scratchcoin.py       # Main node
├── blockchain.py        # Chain management
├── consensus.py         # Proof of Stake
├── transaction.py       # Transaction types
├── smart_contract.py    # VM and contracts
├── wallet.py           # Wallets and accounts
├── economics.py        # Fee burning and inflation
├── crypto_utils.py     # Cryptography
├── example.py          # Demo application
├── test_scratchcoin.py # Tests
├── requirements.txt    # Dependencies (none!)
├── README.md           # Overview
├── ARCHITECTURE.md     # Detailed architecture
├── MATHEMATICS.md      # Math foundations
└── QUICKSTART.md       # This file
```

## Common Patterns

### Pattern: Fund Multiple Accounts

```python
wallets = [Wallet() for _ in range(5)]

for wallet in wallets:
    node.send_transaction(
        sender=node.genesis_address,
        recipient=wallet.address,
        amount=1000,
        fee=1.0,
        signature="genesis_sig"
    )

node.produce_block()  # Process all transactions
```

### Pattern: Multiple Validators

```python
for wallet in wallets:
    node.stake_coins(wallet.address, 500)

# Produce blocks - different validators will be selected
for _ in range(10):
    block = node.produce_block()
    if block:
        print(f"Validator: {block.validator[:8]}")
```

### Pattern: Transaction Batching

```python
# Send multiple transactions
for i in range(10):
    node.send_transaction(sender, recipient, 10, 0.5, sig)

# Process all in one block
node.produce_block()
```

## Tips

1. **Always produce blocks** after transactions to process them
2. **Check balances** before sending transactions
3. **Use low fees** (0.5-1.0) unless you want more deflation
4. **Stake more** for higher validator selection probability
5. **Test contracts** with simple code first
6. **Monitor status** with `node.print_status()`

## Troubleshooting

**"Insufficient balance" error:**
- Check balance with `node.get_balance(address)`
- Produce block to process pending transactions

**"No validators available":**
- Stake coins with `node.stake_coins(address, amount)`
- Minimum stake is 100 coins

**Transaction not processed:**
- Call `node.produce_block()` to create block
- Check if transaction is in pending: `len(node.blockchain.pending_transactions)`

**Contract execution fails:**
- Check gas limit (default 1000)
- Verify contract code syntax
- Check stack operations match

## Next Steps

1. Read `README.md` for overview
2. Read `ARCHITECTURE.md` for system design
3. Read `MATHEMATICS.md` for math foundations
4. Run `example.py` to see it in action
5. Run `test_scratchcoin.py` to verify
6. Build your own application!

## Example Application

```python
from scratchcoin import ScratchCoin
from wallet import Wallet

# Create node
node = ScratchCoin(genesis_supply=1_000_000)

# Create users
alice = Wallet()
bob = Wallet()

# Fund them
node.send_transaction(node.genesis_address, alice.address, 5000, 1, "sig")
node.send_transaction(node.genesis_address, bob.address, 5000, 1, "sig")
node.produce_block()

# They become validators
node.stake_coins(alice.address, 1000)
node.stake_coins(bob.address, 1000)

# They transact
for i in range(5):
    node.send_transaction(alice.address, bob.address, 100, 0.5, "sig")
    node.produce_block()

# Check results
node.print_status()
print(f"Alice: {node.get_balance(alice.address)}")
print(f"Bob: {node.get_balance(bob.address)}")
```

---

Happy coding with ScratchCoin! 🪙
