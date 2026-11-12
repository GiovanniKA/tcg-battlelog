"""Hipergeométrica (M4).

N = cartas desconhecidas (deck + prizes que você não viu), K = cópias ainda desconhecidas, n = cartas compradas.

Como os prizes são uma amostra aleatória das desconhecidas, a mesma conta serve para:
- chance de comprar a carta nas próximas n compras (n = compras);
- chance de ela estar nos prizes (n = prizes restantes).
"""

from math import comb


def exatamente(N, K, n, k):
    if not (0 <= K <= N and 0 <= n <= N):
        raise ValueError("Esperado 0 <= K <= N e 0 <= n <= N.")
    return comb(K, k) * comb(N - K, n - k) / comb(N, n)


def pelo_menos(N, K, n, k=1):
    return 1 - sum(exatamente(N, K, n, i) for i in range(k))
