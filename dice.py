"""Dice Roller — by Shabd Vyas."""
import random, sys

def roll(sides=6, times=1):
    return [random.randint(1, sides) for _ in range(times)]

if __name__ == "__main__":
    sides = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    times = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    print("Rolled:", roll(sides, times))
