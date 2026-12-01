
import random
import tkinter as tk


class SlotMachine:
    def __init__(self, root):
        self.root = root
        self.root.title("Jednoręki bandyta")
        self.root.resizable(False, False)
        self.root.configure(bg="#202434")

        self.symbols = ["1", "2", "3", "4", "5"]
        self.spins = 0
        self.wins = 0

        title = tk.Label(
            root,
            text="JEDNORĘKI BANDYTA",
            font=("Arial", 20, "bold"),
            bg="#202434",
            fg="white"
        )
        title.pack(pady=(18, 8))

        instruction = tk.Label(
            root,
            text="wylosuj trzy te same i wygraj!",
            font=("Arial", 11),
            bg="#202434",
            fg="white"
        )
        instruction.pack(pady=5)

        reels = tk.Frame(root, bg="#202434")
        reels.pack(padx=20, pady=18)

        self.reel_labels = []

        for column in range(3):
            label = tk.Label(
                reels,
                text="?",
                font=("Arial", 32, "bold"),
                width=3,
                height=1,
                bg="white",
                fg="#202434",
                relief="ridge",
                bd=4
            )
            label.grid(row=0, column=column, padx=7)
            self.reel_labels.append(label)

        self.result_label = tk.Label(
            root,
            text="powodzenia!",
            font=("Arial", 15, "bold"),
            bg="#202434",
            fg="#f6d365"
        )
        self.result_label.pack(pady=8)

        self.stats_label = tk.Label(
            root,
            text=self.stats_text(),
            font=("Arial", 11),
            bg="#202434",
            fg="white"
        )
        self.stats_label.pack(pady=5)

        self.spin_button = tk.Button(
            root,
            text="ZAKRĘĆ!",
            font=("Arial", 13, "bold"),
            width=16,
            command=self.spin
        )
        self.spin_button.pack(pady=(12, 8))

        reset_button = tk.Button(
            root,
            text="resetuj statystyki",
            command=self.reset
        )
        reset_button.pack(pady=(0, 18))

    def stats_text(self):
        return f"Losowania: {self.spins}    Wygrane: {self.wins}"

    def spin(self):
        results = [
            random.choice(self.symbols)
            for _ in range(3)
        ]

        for label, symbol in zip(self.reel_labels, results):
            label.config(text=symbol)

        self.spins += 1

        if results[0] == results[1] == results[2]:
            self.wins += 1
            self.result_label.config(
                text="WYGRANA! trzy jednakowe symbole!",
                fg="#68d391"
            )
        else:
            self.result_label.config(
                text="przegrana. spróbuj ponownie!",
                fg="#f6d365"
            )

        self.stats_label.config(text=self.stats_text())

    def reset(self):
        self.spins = 0
        self.wins = 0

        for label in self.reel_labels:
            label.config(text="?")

        self.result_label.config(
            text="powodzenia!",
            fg="#f6d365"
        )

        self.stats_label.config(text=self.stats_text())


if __name__ == "__main__":
    root = tk.Tk()
    game = SlotMachine(root)
    root.mainloop()
