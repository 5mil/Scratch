"""
Basic tests for ScratchCoin cryptocurrency.
"""

from scratchcoin import ScratchCoin
from wallet import Wallet
from smart_contract import SmartContractVM


def test_wallet_creation():
    """Test wallet creation."""
    print("Testing wallet creation...")
    wallet = Wallet()
    assert wallet.address.startswith("0x")
    assert len(wallet.address) == 42
    print("✅ Wallet creation passed")


def test_blockchain_initialization():
    """Test blockchain initialization."""
    print("Testing blockchain initialization...")
    coin = ScratchCoin(genesis_supply=1000000)
    assert coin.blockchain.get_chain_height() == 0
    # Genesis has stake deducted for validator registration
    genesis_stake = min(1000.0, 1000000 * 0.01)
    assert coin.accounts.get_balance(coin.genesis_address) == 1000000 - genesis_stake
    print("✅ Blockchain initialization passed")


def test_staking():
    """Test staking mechanism."""
    print("Testing staking...")
    coin = ScratchCoin(genesis_supply=1000000)
    wallet = Wallet()
    
    # Fund wallet
    coin.send_transaction(coin.genesis_address, wallet.address, 5000, 1.0, "sig")
    coin.produce_block()
    
    # Stake coins
    result = coin.stake_coins(wallet.address, 1000)
    assert result == True
    assert coin.accounts.get_staked_amount(wallet.address) == 1000
    print("✅ Staking passed")


def test_transactions():
    """Test transaction processing."""
    print("Testing transactions...")
    coin = ScratchCoin(genesis_supply=1000000)
    alice = Wallet()
    bob = Wallet()
    
    # Fund Alice
    coin.send_transaction(coin.genesis_address, alice.address, 1000, 1.0, "sig")
    coin.produce_block()
    
    # Alice sends to Bob
    initial_balance = coin.get_balance(alice.address)
    coin.send_transaction(alice.address, bob.address, 100, 0.5, "sig")
    coin.produce_block()
    
    assert coin.get_balance(bob.address) == 100
    assert coin.get_balance(alice.address) == initial_balance - 100 - 0.5
    print("✅ Transactions passed")


def test_fee_burning():
    """Test fee burning mechanism."""
    print("Testing fee burning...")
    coin = ScratchCoin(genesis_supply=1000000)
    alice = Wallet()
    bob = Wallet()
    
    # Fund Alice
    coin.send_transaction(coin.genesis_address, alice.address, 1000, 1.0, "sig")
    coin.produce_block()
    
    # Track supply before transaction
    supply_before = coin.accounts.get_total_supply()
    
    # Send transaction with fee
    coin.send_transaction(alice.address, bob.address, 100, 10.0, "sig")
    coin.produce_block()
    
    # Supply should be less due to burned fees (minus inflation)
    assert coin.economics.total_fees_burned > 0
    print("✅ Fee burning passed")


def test_inflation():
    """Test inflation mechanism."""
    print("Testing inflation...")
    coin = ScratchCoin(genesis_supply=1000000)
    wallet = Wallet()
    
    # Fund and stake
    coin.send_transaction(coin.genesis_address, wallet.address, 5000, 1.0, "sig")
    coin.produce_block()
    coin.stake_coins(wallet.address, 1000)
    
    # Produce blocks to generate inflation
    for _ in range(5):
        coin.produce_block()
    
    assert coin.economics.total_coins_minted > 0
    print("✅ Inflation passed")


def test_smart_contract_vm():
    """Test smart contract VM."""
    print("Testing smart contract VM...")
    vm = SmartContractVM()
    
    # Test arithmetic
    code = """
PUSH 10
PUSH 20
ADD
"""
    result = vm.execute(code, {})
    assert result['success'] == True
    assert result['result'] == 30
    
    # Test multiplication
    code = """
PUSH 5
PUSH 6
MUL
"""
    result = vm.execute(code, {})
    assert result['success'] == True
    assert result['result'] == 30
    
    print("✅ Smart contract VM passed")


def test_blockchain_validation():
    """Test blockchain validation."""
    print("Testing blockchain validation...")
    coin = ScratchCoin(genesis_supply=1000000)
    wallet = Wallet()
    
    # Fund and stake
    coin.send_transaction(coin.genesis_address, wallet.address, 5000, 1.0, "sig")
    coin.produce_block()
    coin.stake_coins(wallet.address, 1000)
    
    # Produce some blocks
    for _ in range(3):
        coin.produce_block()
    
    # Validate chain
    assert coin.blockchain.is_chain_valid() == True
    print("✅ Blockchain validation passed")


def run_all_tests():
    """Run all tests."""
    print("\n" + "="*60)
    print("🧪 Running ScratchCoin Tests")
    print("="*60 + "\n")
    
    tests = [
        test_wallet_creation,
        test_blockchain_initialization,
        test_staking,
        test_transactions,
        test_fee_burning,
        test_inflation,
        test_smart_contract_vm,
        test_blockchain_validation
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"❌ {test.__name__} failed: {e}")
            failed += 1
    
    print("\n" + "="*60)
    print(f"📊 Test Results: {passed} passed, {failed} failed")
    print("="*60 + "\n")
    
    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
