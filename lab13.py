import numpy as np
from math_core import fast_pow, gcd
from rsa_cypher import generate_rsa_keys

varianty = {1: "Да", 2: "Нет", 3: "Воздержался"}


class Server:
    def __init__(self):
        self.p, self.q, self.N, self.d, self.c = generate_rsa_keys(mode="random")
        self.voted_users = set()
        self.used_ballots = set()
        self.itogi = {"Да": 0, "Нет": 0, "Воздержался": 0}

    def sign_blind(self, user, h_blind):
        if user in self.voted_users:
            print(f"[Сервер] ОТКАЗ: {user} уже получал подпись!")
            return None
        self.voted_users.add(user)
        s_blind = fast_pow(h_blind, self.c, self.N)[0]
        return s_blind

    def check_ballot(self, v_num, n, s):
        check_n = fast_pow(s, self.d, self.N)[0]
        print(
            f"[Сервер] Проверка подписи: s^d mod N = {s}^{self.d} mod {self.N} = {check_n}"
        )

        if check_n != n:
            print("[Сервер] ОШИБКА: Подпись неверна!")
            return False
        if n in self.used_ballots:
            print("[Сервер] ОШИБКА: Такой бюллетень уже принимался!")
            return False

        self.used_ballots.add(n)
        ans = varianty[v_num]
        self.itogi[ans] += 1
        print(f"[Сервер] Бюллетень корректен! Голос за '{ans}' засчитан.")
        return True


class Client:
    def __init__(self, N, d):
        self.N = int(N)
        self.d = int(d)

    def create_blind_ballot(self, v_num):
        rnd = int(np.random.randint(10, (self.N // 10) - 2))
        n = rnd * 10 + v_num

        while True:
            r = int(np.random.randint(2, self.N - 1))
            res_gcd, _, _ = gcd(r, self.N)
            if res_gcd[0] == 1:
                r_inv = int(res_gcd[1])
                if r_inv < 0:
                    r_inv += self.N
                break

        r_pow_d = fast_pow(r, self.d, self.N)[0]
        h_blind = (n * r_pow_d) % self.N
        return n, r, r_inv, h_blind

    def unblind(self, s_blind, r_inv):
        return (s_blind * r_inv) % self.N


def start_voting():
    srv = Server()
    cli = Client(srv.N, srv.d)

    print("Параметры сервера(RSA)")
    print(f"p = {srv.p}, q = {srv.q}, N = {srv.N}")
    print(f"Открытый ключ d = {srv.d}, Секретный ключ c = {srv.c}")

    while True:
        user = input("Имя избирателя (или Enter для выхода): ").strip()
        if not user:
            break

        if user.lower() == "победа":
            srv.itogi["Да"] = 100
            print(f"Текущие итоги на сервере: {srv.itogi}")
            continue

        print("Вопрос: ягодки?  1 - Да ;D | 2 - Нет ;c | 3 - Воздержался")
        v_num = int(input("Ваш выбор (1/2/3): "))
        if v_num not in varianty:
            print("Неверный выбор!")
            continue

        n, r, r_inv, h_blind = cli.create_blind_ballot(v_num)
        print(f"\n[Клиент] Число бюллетеня n = {n} (выбор '{varianty[v_num]}')")
        print(f"[Клиент] Маскирующий множитель r = {r}, обратный r^-1 = {r_inv}")
        print(f"[Клиент] Ослепленный бюллетень h_blind = (n * r^d) mod N = {h_blind}")

        s_blind = srv.sign_blind(user, h_blind)
        if s_blind is None:
            continue
        print(f"[Сервер] Слепая подпись s_blind = (h_blind ^ c) mod N = {s_blind}")

        s = cli.unblind(s_blind, r_inv)
        print(f"[Клиент] Снята маска! Подпись сервера s = (s_blind * r^-1) mod N = {s}")

        srv.check_ballot(v_num, n, s)
        print(f"Текущие итоги на сервере: {srv.itogi}")


if __name__ == "__main__":
    start_voting()
