# CLI for mathtools

import argparse
from .calculator import add, subtract, multiply, divide

def main():
  parser = argparse.ArgumentParser(description="Math CLI")
  parser.add_argument("op", choices=["add", "sub", "mul", "div"])
  parser.add_argument("a", type=float)
  parser.add_argument("b", type=float)
  args = parser.parse_args()

  ops = {"add": add, "sub": subtract, "mul": multiply, "div": divide}
  try:
    result = ops[args.op](args.a, args.b)
    print(f"Result: {result}")
  except ValueError as e:
    print(f"Error: {e}")

if __name__ == "__main__":
  main()
