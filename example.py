"""
Example usage of ScratchCoin cryptocurrency.

Demonstrates:
- Creating wallets
- Staking coins
- Sending transactions
- Producing blocks with PoS
- Deploying smart contracts
"""

from scratchcoin import ScratchCoin
from wallet import Wallet


def main():
    print("\n" + "="*60)
    print("🪙  SCRATCHCOIN - Proof of Stake Cryptocurrency")
    print("="*60)
    print("Features:")
    print("  ✓ Proof of Stake consensus")
    print("  ✓ Smart contract support")
    print("  ✓ Fee burning mechanism")
    print("  ✓ Controlled inflation")
    print("  ✓ Based on 19th century mathematics")
    print("="*60 + "\n")
    
    # Initialize the cryptocurrency
    coin = ScratchCoin(genesis_supply=1000000)
    
    # Create wallets
    print("👛 Creating wallets...")
    alice = Wallet()
    bob = Wallet()
    charlie = Wallet()
    
    print(f"   Alice:   {alice.address}")
    print(f"   Bob:     {bob.address}")
    print(f"   Charlie: {charlie.address}")
    
    # Fund wallets from genesis
    print("\n💰 Funding wallets from genesis...")
    genesis = coin.genesis_address
    coin.send_transaction(genesis, alice.address, 10000, 1.0, "genesis_sig")
    coin.send_transaction(genesis, bob.address, 10000, 1.0, "genesis_sig")
    coin.send_transaction(genesis, charlie.address, 10000, 1.0, "genesis_sig")
    
    # Produce first block
    print("\n⛏️  Producing block 1...")
    coin.produce_block()
    
    print(f"\n💵 Balances after funding:")
    print(f"   Alice:   {coin.get_balance(alice.address):.2f}")
    print(f"   Bob:     {coin.get_balance(bob.address):.2f}")
    print(f"   Charlie: {coin.get_balance(charlie.address):.2f}")
    
    # Stake coins to become validators
    print("\n🏦 Staking coins to become validators...")
    coin.stake_coins(alice.address, 1000)
    coin.stake_coins(bob.address, 1500)
    coin.stake_coins(charlie.address, 500)
    
    # Produce block to process staking
    coin.produce_block()
    
    # Send some transactions
    print("\n💸 Sending transactions...")
    coin.send_transaction(alice.address, bob.address, 100, 0.5, alice.sign_transaction("tx1"))
    coin.send_transaction(bob.address, charlie.address, 200, 0.5, bob.sign_transaction("tx2"))
    coin.send_transaction(charlie.address, alice.address, 50, 0.5, charlie.sign_transaction("tx3"))
    
    # Produce blocks
    print("\n⛏️  Producing blocks...")
    for i in range(5):
        block = coin.produce_block()
        if block:
            print(f"   Block #{block.index}: {len(block.transactions)} transactions")
    
    # Deploy a smart contract
    print("\n📜 Deploying smart contract...")
    contract_code = """
# Simple counter contract
PUSH 0
STORE counter
LOAD counter
PUSH 1
ADD
STORE counter
LOAD counter
"""
    contract_addr = coin.deploy_contract(alice.address, contract_code, 5.0)
    if contract_addr:
        print(f"   Contract deployed at: {contract_addr}")
    
    # Produce block to process contract
    coin.produce_block()
    
    # Show final status
    coin.print_status()
    
    # Show final balances
    print("💵 Final Balances:")
    print(f"   Alice:   {coin.get_balance(alice.address):.2f}")
    print(f"   Bob:     {coin.get_balance(bob.address):.2f}")
    print(f"   Charlie: {coin.get_balance(charlie.address):.2f}")
    
    # Verify blockchain
    print(f"\n🔗 Blockchain valid: {coin.blockchain.is_chain_valid()}")
    
    print("\n" + "="*60)
    print("✨ Demo completed successfully!")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
