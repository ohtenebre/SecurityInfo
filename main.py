import math_core
import algorithms
import shamir_cypher
import gamal_cypher
import crypto_utils
import rsa_cypher
import vernam_cypher
import podpisrsa
import podpisgamal
import podpisgost
import podpisfips

## Лаба 1
# res, a, x, p = math_core.fast_pow(mode="random")
# print(f"a: {a}, x: {x}, p: {p}, res: {res}")

# print(math_core.ferma(17))

# res_gcd, a, b = math_core.gcd(mode="random")
# print(f"a: {a}, b: {b}, nod: {res_gcd[0]}, x: {res_gcd[1]}, y: {res_gcd[2]}")

## Лаба 2

# x_found, a, y, p = algorithms.velikan(mode="random")
# print(f"a: {a}, y: {y}, p: {p}, x: {x_found}")

## Лаба 3

# Ya, Yb, Za, Zb, p, g, Xa, Xb = algorithms.diffie_hellman(mode="random")
# print(f"p: {p}, g: {g}")
# print(f"Секреты: Xa={Xa}, Xb={Xb}")
# print(f"Открытые ключи: Ya={Ya}, Yb={Yb}")
# print(f"Общий секрет у Алисы (Za): {Za}")
# print(f"Общий секрет у Боба (Zb): {Zb}")

## Лаба 4

# p = crypto_utils.generate_prime(low=300, high=10000)

# Ca, Da = shamir_cypher.generate_shamir_keys(p)
# Cb, Db = shamir_cypher.generate_shamir_keys(p)

# shamir_cypher.shamir_encrypt_file("files/text.txt", "files/encr_text.txt", Ca, Cb, p)
# shamir_cypher.shamir_decrypt_file("files/encr_text.txt", "files/restored_text.txt", Da, Db, p)

# shamir_cypher.shamir_encrypt_file("files/kitty.png", "files/encr_kitty.png", Ca, Cb, p)
# shamir_cypher.shamir_decrypt_file("files/encr_kitty.png", "files/restored_kitty.png", Da, Db, p)


# print(f"Ключи 1: C={Ca}, D={Da}. Ключи 2: C={Cb}, D={Db}")

## Лаба 5

# p, g, c_B, d_B = gamal_cypher.gamal_encrypt_file("files/kitty.png", "files/encr_kitty.png", mode="random")
# gamal_cypher.gamal_decrypt_file(
#     "files/encr_kitty.png", "files/restored_kitty.png", p, c_B
# )

## Лаба 6

# p, q, N, d, c = rsa_cypher.generate_rsa_keys(mode="random")

# rsa_cypher.rsa_encrypt_file("files/kitty.png", "files/encr_kitty.png", d, N)
# rsa_cypher.rsa_decrypt_file("files/encr_kitty.png", "files/restored_kitty.png", c, N)

## Лаба 7

# key = vernam_cypher.vernam_encrypt_file(
#     "files/kitty.png", "files/encr_kitty.png", mode="dh"
# )
# vernam_cypher.vernam_decrypt_file(
#     "files/encr_kitty.png", "files/restored_kitty.png", key
# )

## Лаба 8
# N, d = podpisrsa.podpisat("files/kitty.png")
# res = podpisrsa.proverka_podpisi("files/kitty.png", "files/podpis.sig", N, d)
# print(res)

## Лаба 9
# p = crypto_utils.generate_prime(low=300, high=10000)
# g, d_B = podpisgamal.podpisat("files/kitty.png", p)
# res = podpisgamal.proverka_podpisi("files/kitty.png", "files/podpis.sig", p, g, d_B)
# print(res)

## Лаба 10
# p, q, a, y = podpisgost.podpisat("files/kitty.png")
# res = podpisgost.proverka_podpisi("files/kitty.png", "files/podpis.sig", p, q, a, y)
# print(res)

## Лаба 11
p, q, a, y = podpisfips.podpisat("files/kitty.png")
res = podpisfips.proverka_podpisi("files/kitty.png", "files/podpis.sig", p, q, a, y)
print(res)