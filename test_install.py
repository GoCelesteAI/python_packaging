# Test mathtools installation

import mathtools

print("=== Testing mathtools ===")
print(f"Version: {mathtools.__version__}")

print("\n=== add(10, 5) ===")
print(mathtools.add(10, 5))

print("\n=== subtract(10, 5) ===")
print(mathtools.subtract(10, 5))

print("\n=== multiply(10, 5) ===")
print(mathtools.multiply(10, 5))

print("\n=== divide(10, 5) ===")
print(mathtools.divide(10, 5))
