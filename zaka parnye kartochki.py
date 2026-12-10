import random
import tkinter as tk
from tkinter import messagebox


class Igra:
    def __init__(self):
        self.okno = tk.Tk()
        self.okno.title("Парные карточки")

        self.kartinki = [tk.PhotoImage(file=f"images/{i}.png") for i in range(1, 9)]
        self.rubashka = tk.PhotoImage(width=120, height=90)

        self.nadpis = tk.Label(self.okno, text="", font=("Arial", 12, "bold"))
        self.nadpis.grid(row=0, column=0, columnspan=4, pady=10)

        self.knopki = []
        for i in range(16):
            btn = tk.Button(
                self.okno,
                image=self.rubashka,
                width=120,
                height=90,
                bg="#bae6fd",
                command=lambda n=i: self.najatie(n),
            )
            btn.grid(row=1 + i // 4, column=i % 4, padx=5, pady=5)
            self.knopki.append(btn)

        tk.Button(self.okno, text="Заново", command=self.zanovo).grid(
            row=5, column=0, columnspan=4, pady=10
        )

        self.zanovo()

    def zanovo(self):
        self.kartochki = self.kartinki * 2
        random.shuffle(self.kartochki)
        self.ugadano = []
        self.pervaya = None
        self.zhdem = False
        self.hody = 0
        self.nadpis.config(text="Ходы: 0 из 16")
        for btn in self.knopki:
            btn.config(image=self.rubashka, bg="#bae6fd")

    def najatie(self, n):
        if self.zhdem or n in self.ugadano or n == self.pervaya:
            return

        self.knopki[n].config(image=self.kartochki[n], bg="#60a5fa")

        if self.pervaya is None:
            self.pervaya = n
            return

        self.hody += 1
        self.nadpis.config(text=f"Ходы: {self.hody} из 16")

        if self.kartochki[self.pervaya] == self.kartochki[n]:
            self.ugadano += [self.pervaya, n]
            self.knopki[self.pervaya].config(bg="#d8b4fe")
            self.knopki[n].config(bg="#d8b4fe")
            self.pervaya = None
            self.proverka()
        else:
            self.zhdem = True
            a, b = self.pervaya, n
            self.okno.after(1000, lambda: self.zakryt(a, b))

    def zakryt(self, a, b):
        self.knopki[a].config(image=self.rubashka, bg="#bae6fd")
        self.knopki[b].config(image=self.rubashka, bg="#bae6fd")
        self.pervaya = None
        self.zhdem = False
        self.proverka()

    def proverka(self):
        if len(self.ugadano) == 16:
            messagebox.showinfo("Победа!", f"Все пары найдены за {self.hody} ходов!")
            self.zanovo()
        elif self.hody >= 16:
            messagebox.showinfo("Поражение", "Закончились 16 ходов!")
            self.zanovo()


igra = Igra()
igra.okno.mainloop()