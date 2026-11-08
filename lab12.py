import tkinter as tk
import numpy as np
from math_core import fast_pow
from crypto_utils import generate_prime
from shamir_cypher import generate_shamir_keys

mast = ["♠", "♥", "♦", "♣"]
znach = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]


def decrypt_card(card, players_list, keys, p):
    res = card
    for idx in players_list:
        D = keys[idx][1]
        res = fast_pow(res, D, p)[0]
    return res


def mental_poker(n_players, n_cards):
    log = []
    p = int(generate_prime(1000, 10000))
    log.append(f"Сгенерировано простое число p = {p}")

    base = [r + s for s in mast for r in znach]
    cards_dict = {}
    for i in range(n_cards):
        cards_dict[i + 2] = base[i] if i < 52 else f"K_{i+1}"

    keys = []
    for i in range(n_players):
        C, D = generate_shamir_keys(p)
        keys.append((int(C), int(D)))
        log.append(f"Игрок {i+1}: ключи C={C}, D={D} (C*D mod {p-1} = 1)")

    koloda = list(cards_dict.keys())
    for i, (C, D) in enumerate(keys):
        koloda = [fast_pow(k, C, p)[0] for k in koloda]
        np.random.shuffle(koloda)
    log.append(f"\nКолода зашифрована всеми C_i и перемешана.")
    log.append(f"Верхние карты в зашифрованном виде: {koloda[:7]}...\n")

    hands = []
    pos = 0
    for i in range(n_players):
        igrok_cards = []
        for _ in range(2):
            enc = koloda[pos]
            pos += 1

            others = [j for j in range(n_players) if j != i]
            temp = decrypt_card(enc, others, keys, p)
            m = decrypt_card(temp, [i], keys, p)
            karta = cards_dict[m]
            igrok_cards.append(karta)
            log.append(
                f"Игрок {i+1}: шифр {enc} -> чужие сняли замки ({temp}) -> снял свой D_{i+1} -> M={m} [{karta}]"
            )
        hands.append(igrok_cards)

    log.append("")
    stol = []
    vse = list(range(n_players))
    for idx in range(5):
        enc = koloda[pos]
        pos += 1
        m = decrypt_card(enc, vse, keys, p)
        karta = cards_dict[m]
        stol.append(karta)
        log.append(f"Стол #{idx+1}: шифр {enc} -> все сняли D_i -> M={m} [{karta}]")

    return p, keys, hands, stol, "\n".join(log)


def draw_card(parent, text):
    color = "#cc0000" if ("♥" in text or "♦" in text) else "#000000"
    lbl = tk.Label(
        parent,
        text=text,
        fg=color,
        bg="white",
        font=("Arial", 14, "bold"),
        width=4,
        height=2,
        relief="raised",
        bd=2,
    )
    lbl.pack(side=tk.LEFT, padx=4, pady=4)


def start_gui():
    root = tk.Tk()
    root.title("Ментальный покер")
    root.geometry("760x680")
    root.configure(bg="#2b2b2b")

    top = tk.Frame(root, bg="#2b2b2b", pady=10)
    top.pack()

    tk.Label(top, text="Игроков:", fg="white", bg="#2b2b2b", font=("Arial", 11)).pack(
        side=tk.LEFT
    )
    ent_p = tk.Entry(top, width=5, font=("Arial", 11))
    ent_p.insert(0, "3")
    ent_p.pack(side=tk.LEFT, padx=6)

    tk.Label(top, text="Карт:", fg="white", bg="#2b2b2b", font=("Arial", 11)).pack(
        side=tk.LEFT
    )
    ent_c = tk.Entry(top, width=5, font=("Arial", 11))
    ent_c.insert(0, "52")
    ent_c.pack(side=tk.LEFT, padx=6)

    lbl_p = tk.Label(
        top, text="p = ...", fg="#aaaaaa", bg="#2b2b2b", font=("Consolas", 11)
    )
    lbl_p.pack(side=tk.LEFT, padx=15)

    stol_frame = tk.LabelFrame(
        root,
        text=" Карты на столе ",
        fg="white",
        bg="#1e5631",
        font=("Arial", 11, "bold"),
        padx=10,
        pady=10,
    )
    stol_frame.pack(fill=tk.X, padx=15, pady=5)

    igroki_frame = tk.Frame(root, bg="#2b2b2b")
    igroki_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=5)

    log_box = tk.Text(
        root, height=11, bg="#141414", fg="#66ff66", font=("Consolas", 10)
    )
    log_box.pack(fill=tk.X, padx=15, pady=10)

    def razdat():
        for w in stol_frame.winfo_children():
            w.destroy()
        for w in igroki_frame.winfo_children():
            w.destroy()
        log_box.delete(1.0, tk.END)

        n_p = int(ent_p.get())
        n_c = int(ent_c.get())

        if n_c < n_p * 2 + 5:
            lbl_p.config(text="Мало карт!")
            return

        p, keys, hands, stol, log_str = mental_poker(n_p, n_c)
        lbl_p.config(text=f"p = {p}")
        log_box.insert(tk.END, log_str)

        for k in stol:
            draw_card(stol_frame, k)

        for i in range(n_p):
            c, d = keys[i]
            box = tk.LabelFrame(
                igroki_frame,
                text=f" Игрок {i+1} (C={c}, D={d}) ",
                fg="#dddddd",
                bg="#383838",
                font=("Consolas", 10),
                padx=8,
                pady=6,
            )
            box.grid(row=i // 3, column=i % 3, padx=6, pady=6, sticky="nsew")

            for k in hands[i]:
                draw_card(box, k)

    tk.Button(
        top,
        text="Раздать",
        command=razdat,
        bg="#4caf50",
        fg="white",
        font=("Arial", 10, "bold"),
        padx=10,
    ).pack(side=tk.LEFT, padx=10)

    razdat()
    root.mainloop()


if __name__ == "__main__":
    start_gui()
