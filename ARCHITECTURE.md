# ScratchCoin Architecture

## System Overview

ScratchCoin is a complete cryptocurrency implementation featuring Proof of Stake consensus, smart contract support, fee burning, and controlled inflation. This document describes the system architecture.

## Component Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      ScratchCoin Node                        │
│  ┌──────────────────────────────────────────────────────┐   │
│  │              Application Layer                        │   │
│  │  • example.py (Demo)                                 │   │
│  │  • User Applications                                 │   │
│  └──────────────────────────────────────────────────────┘   │
│                            │                                 │
│  ┌──────────────────────────────────────────────────────┐   │
│  │            Core Cryptocurrency Layer                  │   │
│  │  • scratchcoin.py (Main Node)                        │   │
│  │  • Transaction Processing                            │   │
│  │  • Block Production                                  │   │
│  │  • State Management                                  │   │
│  └──────────────────────────────────────────────────────┘   │
│           │            │            │            │           │
│  ┌────────┴──┐  ┌──────┴──────┐  ┌─┴────────┐  ┌──┴───────┐│
│  │Blockchain │  │  Consensus  │  │ Accounts │  │Economics ││
│  │           │  │    (PoS)    │  │  Wallet  │  │          ││
│  │blockchain │  │  consensus  │  │  wallet  │  │economics ││
│  │    .py    │  │     .py     │  │    .py   │  │   .py    ││
│  └───────────┘  └─────────────┘  └──────────┘  └──────────┘│
│                                                               │
│  ┌─────────────────────┐  ┌──────────────────────────────┐  │
│  │   Transactions      │  │     Smart Contracts          │  │
│  │  transaction.py     │  │   smart_contract.py          │  │
│  └─────────────────────┘  └──────────────────────────────┘  │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐   │
│  │              Cryptographic Layer                      │   │
│  │  crypto_utils.py                                     │   │
│  │  • Hashing  • Signatures  • Address Generation      │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## Core Modules

### 1. scratchcoin.py - Main Node

**Purpose**: Orchestrates all components and provides the main API.

**Key Responsibilities**:
- Initialize all subsystems
- Process transactions
- Coordinate block production
- Manage node state
- Provide public API

**Key Methods**:
- `create_wallet()`: Create new wallet
- `send_transaction()`: Submit transaction
- `stake_coins()`: Stake for validation
- `produce_block()`: Create new block
- `deploy_contract()`: Deploy smart contract
- `get_balance()`: Query balance
- `get_status()`: Get node status

### 2. blockchain.py - Blockchain Management

**Purpose**: Manage the blockchain data structure.

**Components**:
- `Block`: Individual block structure
- `Blockchain`: Chain management

**Key Features**:
- Genesis block creation
- Block creation and appending
- Chain validation
- Block retrieval by height/hash
- Pending transaction pool

**Data Flow**:
```
Transaction → Pending Pool → Block → Chain
```

### 3. consensus.py - Proof of Stake

**Purpose**: Implement PoS consensus mechanism.

**Components**:
- `Validator`: Validator state and information
- `ProofOfStake`: Consensus logic

**Key Features**:
- Validator registration/unregistration
- Weighted random validator selection
- Stake management
- Validator slashing (for misbehavior)

**Selection Algorithm**:
```
1. Get all active validators
2. Calculate total stake
3. Use seed for deterministic randomness
4. Select validator weighted by stake
5. Update validator statistics
```

### 4. transaction.py - Transaction Types

**Purpose**: Define transaction structures.

**Components**:
- `Transaction`: Standard value transfer
- `SmartContractTransaction`: Contract deployment/calls

**Transaction Lifecycle**:
```
Create → Sign → Submit → Pending Pool → Block → Execute
```

**Fields**:
- sender, recipient, amount, fee
- signature, nonce, timestamp
- tx_hash (for identification)

### 5. smart_contract.py - Smart Contract System

**Purpose**: Execute smart contracts.

**Components**:
- `SmartContractVM`: Stack-based virtual machine
- `SmartContract`: Deployed contract instance

**VM Instructions**:
- Stack: PUSH, POP, DUP
- Arithmetic: ADD, SUB, MUL, DIV, MOD
- Comparison: EQ, LT, GT
- Memory: STORE, LOAD
- Context: SENDER, VALUE

**Execution Flow**:
```
Code → Parse → Execute → Result
         ↓
      Stack Operations
         ↓
      Gas Counting
```

### 6. wallet.py - Account Management

**Purpose**: Manage wallets and account state.

**Components**:
- `Wallet`: User wallet with keys and address
- `AccountState`: Global account state

**Account State Tracks**:
- Balances: Address → Balance mapping
- Nonces: Address → Nonce (for replay protection)
- Staked: Address → Staked amount

**Operations**:
- Balance queries and updates
- Stake/unstake
- Nonce management

### 7. economics.py - Economic Model

**Purpose**: Implement tokenomics.

**Features**:
- **Inflation**: New coins minted per block
  - Formula: `(total_supply × 0.05) / blocks_per_year`
  - 5% annual inflation rate
  
- **Fee Burning**: Fees destroyed
  - 100% of fees burned
  - Creates deflationary pressure
  
- **Net Effect**: Balance between inflation and deflation

**Statistics Tracked**:
- Total minted (inflation)
- Total burned (deflation)
- Net inflation
- Current rates

### 8. crypto_utils.py - Cryptographic Utilities

**Purpose**: Provide cryptographic primitives.

**Functions**:
- `simple_hash()`: SHA-256 hashing
- `create_merkle_root()`: Merkle tree construction
- `generate_address()`: Address from public key
- `sign_data()`: Sign data (simplified)
- `verify_signature()`: Verify signature
- `calculate_timestamp()`: Unix timestamp

**Note**: Uses simplified cryptography for demonstration. Production systems should use proper ECDSA or similar.

## Data Flows

### Transaction Flow

```
1. User creates transaction
   ↓
2. Transaction signed with wallet
   ↓
3. Submit to node
   ↓
4. Validate (balance, signature, nonce)
   ↓
5. Add to pending pool
   ↓
6. Validator includes in block
   ↓
7. Execute transaction (update state)
   ↓
8. Transaction confirmed
```

### Block Production Flow

```
1. PoS selects validator
   ↓
2. Validator creates block
   ↓
3. Include pending transactions
   ↓
4. Calculate Merkle root
   ↓
5. Hash block
   ↓
6. Process transactions:
   - Update balances
   - Execute contracts
   - Burn fees
   ↓
7. Award block reward (inflation)
   ↓
8. Append block to chain
   ↓
9. Broadcast to network (in full implementation)
```

### Smart Contract Flow

```
Deployment:
  Code → Transaction → Block → Store Contract

Execution:
  Call → Load Contract → VM Execute → Update State
```

## State Management

### Global State

The node maintains several state stores:

1. **Blockchain State**:
   - Chain of blocks
   - Pending transactions

2. **Account State**:
   - All balances
   - All nonces
   - All staked amounts

3. **Consensus State**:
   - Validator registry
   - Validator statistics
   - Current epoch

4. **Contract State**:
   - Deployed contracts
   - Contract storage

5. **Economic State**:
   - Total minted
   - Total burned
   - Current rates

### State Updates

State updates happen atomically during block processing:

```
For each transaction in block:
  1. Deduct from sender (amount + fee)
  2. Add to recipient
  3. Burn fee
  4. Execute contract (if applicable)
  5. Increment nonce
  6. Update statistics
```

## Economic Model

### Token Supply Dynamics

```
Supply(t+1) = Supply(t) + Block_Reward - Fees_Burned

Where:
  Block_Reward = (Supply(t) × 0.05) / blocks_per_year
  Fees_Burned = Σ(transaction fees in block)
```

### Inflation vs Deflation

- **Inflationary Force**: Block rewards create new coins
- **Deflationary Force**: Fee burning destroys coins
- **Net Effect**: Depends on transaction volume

Example:
- High transaction volume → More fees burned → Deflationary
- Low transaction volume → Less fees burned → Inflationary

### Validator Incentives

Validators earn:
- Block rewards (from inflation)
- Note: Fees are burned, not given to validators

This incentivizes:
- Long-term thinking (inflation rewards)
- Network security (stake at risk)

## Security Considerations

### Chain Security

1. **Hash Linking**: Each block links to previous via hash
2. **Merkle Trees**: Transaction integrity
3. **Validation**: Chain validation on demand

### Consensus Security

1. **Stake-based**: More stake → More influence
2. **Slashing**: Misbehavior → Lose stake
3. **Minimum Stake**: Prevents spam validators

### Transaction Security

1. **Signatures**: Transactions must be signed
2. **Nonces**: Prevent replay attacks
3. **Balance Checks**: Prevent double-spending

### Smart Contract Security

1. **Gas Limits**: Prevent infinite loops
2. **Sandboxing**: Isolated execution
3. **Deterministic**: Same input → Same output

## Scalability Considerations

Current limitations (for demonstration):
- Single-threaded block production
- In-memory state (no persistence)
- No network layer (single node)

For production:
- Add database for persistence
- Implement P2P networking
- Add transaction mempool optimization
- Implement state sharding
- Add parallel transaction processing

## Future Extensions

Possible enhancements:
1. Persistent storage (database)
2. P2P networking
3. Advanced smart contract features
4. Governance mechanisms
5. Cross-chain bridges
6. Privacy features
7. Advanced consensus (BFT)
8. Light clients
9. State pruning
10. Transaction compression

## Testing

Test coverage:
- ✅ Wallet creation
- ✅ Blockchain initialization
- ✅ Staking
- ✅ Transactions
- ✅ Fee burning
- ✅ Inflation
- ✅ Smart contract VM
- ✅ Blockchain validation

See `test_scratchcoin.py` for test implementations.

## Usage Examples

See `example.py` for complete usage demonstration covering:
- Wallet creation
- Funding accounts
- Staking for validation
- Sending transactions
- Block production
- Smart contract deployment
- Status monitoring

## Conclusion

ScratchCoin demonstrates a complete cryptocurrency implementation with:
- ✅ Functional blockchain
- ✅ PoS consensus
- ✅ Smart contracts
- ✅ Economic model
- ✅ 19th century mathematics
- ✅ Clean architecture
- ✅ Comprehensive testing

All built from scratch with no external blockchain dependencies.
