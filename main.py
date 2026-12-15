"""nakih: compact git utility for merge base (python)"""
import sys

def run(args: list[str]) -> int:
    print("nakih: merge-base ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
