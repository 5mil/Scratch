"""
Simple stack-based virtual machine for smart contracts.
Uses basic stack operations from computer science fundamentals.
"""

from typing import List, Dict, Any


class SmartContractVM:
    """
    A simple stack-based virtual machine for executing smart contracts.
    
    Operations use basic stack manipulation and arithmetic (19th century concepts).
    """
    
    def __init__(self, max_gas: int = 1000):
        """
        Initialize the VM.
        
        Args:
            max_gas: Maximum gas allowed for execution
        """
        self.stack = []
        self.memory = {}
        self.gas_used = 0
        self.max_gas = max_gas
    
    def execute(self, code: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute smart contract code.
        
        Args:
            code: Smart contract code (series of operations)
            context: Execution context (sender, value, etc.)
        
        Returns:
            Result dictionary with success status and return value
        """
        self.stack = []
        self.memory = {'context': context}
        self.gas_used = 0
        
        try:
            operations = code.strip().split('\n')
            for operation in operations:
                if self.gas_used >= self.max_gas:
                    return {'success': False, 'error': 'Out of gas'}
                
                self._execute_operation(operation.strip())
                self.gas_used += 1
            
            result = self.stack[-1] if self.stack else None
            return {'success': True, 'result': result, 'gas_used': self.gas_used}
        
        except Exception as e:
            return {'success': False, 'error': str(e), 'gas_used': self.gas_used}
    
    def _execute_operation(self, op: str):
        """Execute a single operation."""
        if not op or op.startswith('#'):  # Comment
            return
        
        parts = op.split()
        instruction = parts[0].upper()
        
        # Stack operations
        if instruction == 'PUSH':
            value = self._parse_value(parts[1])
            self.stack.append(value)
        
        elif instruction == 'POP':
            if self.stack:
                self.stack.pop()
        
        elif instruction == 'DUP':
            if self.stack:
                self.stack.append(self.stack[-1])
        
        # Arithmetic operations (19th century math)
        elif instruction == 'ADD':
            b = self.stack.pop()
            a = self.stack.pop()
            self.stack.append(a + b)
        
        elif instruction == 'SUB':
            b = self.stack.pop()
            a = self.stack.pop()
            self.stack.append(a - b)
        
        elif instruction == 'MUL':
            b = self.stack.pop()
            a = self.stack.pop()
            self.stack.append(a * b)
        
        elif instruction == 'DIV':
            b = self.stack.pop()
            a = self.stack.pop()
            if b == 0:
                raise ValueError("Division by zero")
            self.stack.append(a // b if isinstance(a, int) and isinstance(b, int) else a / b)
        
        elif instruction == 'MOD':
            b = self.stack.pop()
            a = self.stack.pop()
            self.stack.append(a % b)
        
        # Comparison operations
        elif instruction == 'EQ':
            b = self.stack.pop()
            a = self.stack.pop()
            self.stack.append(1 if a == b else 0)
        
        elif instruction == 'LT':
            b = self.stack.pop()
            a = self.stack.pop()
            self.stack.append(1 if a < b else 0)
        
        elif instruction == 'GT':
            b = self.stack.pop()
            a = self.stack.pop()
            self.stack.append(1 if a > b else 0)
        
        # Memory operations
        elif instruction == 'STORE':
            key = parts[1]
            value = self.stack.pop()
            self.memory[key] = value
        
        elif instruction == 'LOAD':
            key = parts[1]
            value = self.memory.get(key, 0)
            self.stack.append(value)
        
        # Context operations
        elif instruction == 'SENDER':
            self.stack.append(self.memory['context'].get('sender', ''))
        
        elif instruction == 'VALUE':
            self.stack.append(self.memory['context'].get('value', 0))
        
        else:
            raise ValueError(f"Unknown instruction: {instruction}")
    
    def _parse_value(self, value_str: str):
        """Parse a value from string."""
        try:
            if '.' in value_str:
                return float(value_str)
            else:
                return int(value_str)
        except ValueError:
            return value_str


class SmartContract:
    """Represents a deployed smart contract."""
    
    def __init__(self, address: str, code: str, owner: str):
        """
        Initialize a smart contract.
        
        Args:
            address: Contract address
            code: Contract code
            owner: Contract owner address
        """
        self.address = address
        self.code = code
        self.owner = owner
        self.storage = {}
        self.balance = 0
    
    def execute(self, function_call: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute a function call on this contract.
        
        Args:
            function_call: Function to call
            context: Execution context
        
        Returns:
            Execution result
        """
        vm = SmartContractVM()
        full_context = {**context, 'contract': self.address, 'storage': self.storage}
        result = vm.execute(self.code, full_context)
        return result
    
    def __str__(self) -> str:
        return f"Contract[{self.address[:8]}] owned by {self.owner[:8]}"
