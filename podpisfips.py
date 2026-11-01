import hashlib
import numpy as np
from math_core import fast_pow, gcd
from crypto_utils import generate_prime
from math_core import ferma


def generate_dsa_keys(low=300, high=5000):
    while True:
        q = generate_prime(low=10, high=100)
        for k in range(2, 100, 2):
            p = k * q + 1
            if ferma(p):
                break
        else:
            continue
        break

    while True:
        h = np.random.randint(2, p - 1)
        g = fast_pow(h, (p - 1) // q, p)[0]
        if g > 1:
            break

    x = int(np.random.randint(1, q))

    y = fast_pow(g, x, p)[0]

    return p, q, g, x, y


def podpisat(path):
    with open(path, "rb") as f:
        data = f.read()

    md5_hash = hashlib.md5(data).digest()

    p, q, g, x, y = generate_dsa_keys()

    m = int.from_bytes(md5_hash, byteorder="big") % q
    if m == 0:
        m = 1

    while True:
        k = int(np.random.randint(1, q))

        r = fast_pow(g, k, p)[0] % q
        if r == 0:
            continue

        u = gcd(k, q)[0]
        k_inv = u[1]

        s = (k_inv * (m + x * r)) % q
        if s != 0:
            break

    podpis_bytes = r.to_bytes(4, byteorder="big") + s.to_bytes(4, byteorder="big")

    with open("files/podpis.sig", "wb") as f:
        f.write(podpis_bytes)

    return p, q, g, y


def proverka_podpisi(path_file, path_podpis, p, q, g, y):
    with open(path_file, "rb") as f:
        data = f.read()

    md5_hash = hashlib.md5(data).digest()

    m = int.from_bytes(md5_hash, byteorder="big") % q
    if m == 0:
        m = 1

    with open(path_podpis, "rb") as f:
        podpis = f.read()

    if len(podpis) != 8:
        return False

    r = int.from_bytes(podpis[:4], byteorder="big")
    s = int.from_bytes(podpis[4:], byteorder="big")

    if not (0 < r < q) or not (0 < s < q):
        return False

    u_s = gcd(s, q)[0]
    w = u_s[1]

    u1 = (m * w) % q
    u2 = (r * w) % q

    val1 = fast_pow(g, u1, p)[0]
    val2 = fast_pow(y, u2, p)[0]

    v = ((val1 * val2) % p) % q

    return v == r
