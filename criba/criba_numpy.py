import sys
import numpy as np

def criba(n):
    if n < 2:
        return 0
    is_prime = np.ones(n + 1, dtype=np.bool_)
    is_prime[0] = False
    is_prime[1] = False

    i = 2
    while i * i <= n:
        if is_prime[i]:
            is_prime[i*i::i] = False
        i += 1

    return int(np.count_nonzero(is_prime[2:]))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"uso: {sys.argv[0]} N", file=sys.stderr)
        sys.exit(1)
    n = int(sys.argv[1])
    print(criba(n))
