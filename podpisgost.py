import hashlib
import numpy as np
from math_core import fast_pow, gcd
from crypto_utils import generate_prime
from math_core import ferma


def generate_gost_keys(low=300, high=5000):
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
        d = np.random.randint(2, p - 1)
        # Истинное основание а по госту
        a = fast_pow(d, (p - 1) // q, p)[0]
        if a > 1:
            break

    # секретный ключ пользователя
    x = int(np.random.randint(1, q))

    # открытый ключ пользователя
    y = fast_pow(a, x, p)[0]

    return p, q, a, x, y


def podpisat(path):
    with open(path, "rb") as f:
        data = f.read()

    md5_hash = hashlib.md5(data).digest()

    p, q, a, x, y = generate_gost_keys()

    m = int.from_bytes(md5_hash, byteorder="big") % q
    if m == 0:
        m = 1

    while True:
        # Сессионный ключ
        k = int(np.random.randint(1, q))

        r = fast_pow(a, k, p)[0] % q
        if r == 0:
            continue

        s = (k * m + x * r) % q
        if s != 0:
            break

    podpis_bytes = r.to_bytes(4, byteorder="big") + s.to_bytes(4, byteorder="big")

    with open("files/podpis.sig", "wb") as f:
        f.write(podpis_bytes)

    return p, q, a, y


def proverka_podpisi(path_file, path_podpis, p, q, a, y):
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

    u = gcd(m, q)[0]
    v = u[1]

    z1 = (s * v) % q
    z2 = ((q - r) * v) % q

    val1 = fast_pow(a, z1, p)[0]
    val2 = fast_pow(y, z2, p)[0]

    R = ((val1 * val2) % p) % q

    return R == r
