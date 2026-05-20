import sys

def criba(n):
    if n < 2:
        return 0
    is_prime = bytearray(b'\x01' * (n + 1))
    is_prime[0] = 0
    is_prime[1] = 0

    i = 2
    while i * i <= n:
        if is_prime[i]:
            j = i * i
            while j <= n:
                is_prime[j] = 0
                j += i
        i += 1

    count = 0
    for k in range(2, n + 1):
        if is_prime[k]:
            count += 1
    return count

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"uso: {sys.argv[0]} N", file=sys.stderr)
        sys.exit(1)
    n = int(sys.argv[1])
    print(criba(n))
