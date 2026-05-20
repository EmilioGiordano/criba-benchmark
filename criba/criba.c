#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char *argv[]) {
    if (argc != 2) {
        fprintf(stderr, "uso: %s N\n", argv[0]);
        return 1;
    }
    long n = atol(argv[1]);
    if (n < 2) { printf("0\n"); return 0; }

    // is_prime[i] = 1 si i es primo, 0 si no
    char *is_prime = malloc(n + 1);
    if (!is_prime) { fprintf(stderr, "fallo malloc\n"); return 1; }
    memset(is_prime, 1, n + 1);
    is_prime[0] = is_prime[1] = 0;

    for (long i = 2; (long long)i * i <= n; i++) {
        if (is_prime[i]) {
            for (long j = i * i; j <= n; j += i) {
                is_prime[j] = 0;
            }
        }
    }

    long count = 0;
    for (long i = 2; i <= n; i++) {
        if (is_prime[i]) count++;
    }

    printf("%ld\n", count);
    free(is_prime);
    return 0;
}
