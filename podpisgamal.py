import numpy as np
import crypto_utils
from math_core import fast_pow, gcd
from crypto_utils import generate_prime

import hashlib

from gamal_cypher import generate_gamel_keys


def podpisat(path, p):
    with open(path, "rb") as f:
        data = f.read()

    md5_hash = hashlib.md5(data).digest()
    m = int.from_bytes(md5_hash, byteorder="big") % (p - 1)
    if m == 0:
        m = 1

    g, c_B, d_B = generate_gamel_keys(p)

    while True:
        k = int(np.random.randint(2, p - 1))
        if gcd(k, p - 1)[0][0] == 1:
            break

    a = fast_pow(g, k, p)[0]

    u = gcd(k, p - 1)[0]
    k_inv = u[1]

    b = ((m - c_B * a) * k_inv) % (p - 1)

    podpis_bytes = a.to_bytes(4, byteorder="big") + b.to_bytes(4, byteorder="big")

    with open("files/podpis.sig", "wb") as f:
        f.write(podpis_bytes)

    return g, d_B


def proverka_podpisi(path_file, path_podpis, p, g, d_B):
    with open(path_file, "rb") as f:
        data = f.read()

    md5_hash = hashlib.md5(data).digest()
    m = int.from_bytes(md5_hash, byteorder="big") % (p - 1)
    if m == 0:
        m = 1

    with open(path_podpis, "rb") as f:
        podpis = f.read()

    if len(podpis) != 8:
        return False

    a = int.from_bytes(podpis[:4], byteorder="big")
    b = int.from_bytes(podpis[4:], byteorder="big")

    if not (0 < a < p) or not (0 < b < p - 1):
        return False

    val1 = fast_pow(d_B, a, p)[0]
    val2 = fast_pow(a, b, p)[0]
    left_side = (val1 * val2) % p

    right_side = fast_pow(g, m, p)[0]

    return left_side == right_side
