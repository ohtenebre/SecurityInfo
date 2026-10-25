import numpy as np
import crypto_utils
from math_core import fast_pow, gcd
from crypto_utils import generate_prime

import hashlib

import rsa_cypher


def podpisat(path):
    with open(path, "rb") as f:
        data = f.read()

    md5_hash = hashlib.md5(data).digest()

    p, q, N, d, c = rsa_cypher.generate_rsa_keys(mode="random")

    podpis = []

    for byte in md5_hash:
        podpis.append(fast_pow(byte, c, N)[0].to_bytes(4, byteorder="big"))

    podpis_bytes = b"".join(podpis)

    with open("files/podpis.sig", "wb") as f:
        f.write(podpis_bytes)

    return N, d


def proverka_podpisi(path_file, path_podpis, N, d):
    with open(path_file, "rb") as f:
        data = f.read()
    md5_hash = hashlib.md5(data).digest()

    with open(path_podpis, "rb") as f:
        podpis = f.read()

    if len(podpis) != 64:
        return False

    decrypted = []
    for i in range(0, 64, 4):
        chunk = podpis[i : i + 4]
        s = int.from_bytes(chunk, byteorder="big")

        w = fast_pow(s, d, N)[0]
        if not (0 <= w <= 255):
            return False

        decrypted.append(w)

    decrypted_bytes = bytes(decrypted)

    return decrypted_bytes == md5_hash
