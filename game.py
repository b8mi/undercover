from tkinter import messagebox
import random
import tkinter as tk

WORDS = {
    "Everyday": [
        "Backpack", "Toothbrush", "Umbrella", "Microwave", "Sunglasses", "Pillow",
        "Passport", "Elevator", "Wallet", "Headphones", "Mirror", "Flashlight",
        "Notebook", "Suitcase", "Calendar", "Remote Control", "Water Bottle",
        "Keyboard", "Refrigerator", "Alarm Clock", "Sneakers", "Towel"
    ],
    "Food": [
        "Pizza", "Sushi", "Burger", "Pancakes", "Popcorn", "Watermelon",
        "Chocolate", "Shawarma", "Ice Cream", "French Fries", "Tacos", "Donuts",
        "Spaghetti", "Mango", "Cheesecake", "Sandwich", "Falafel", "Cupcake",
        "Pasta", "Waffles", "Nachos", "Strawberries"
    ],
    "Animals": [
        "Penguin", "Dolphin", "Elephant", "Giraffe", "Octopus", "Kangaroo",
        "Crocodile", "Butterfly", "Owl", "Panda", "Shark", "Turtle",
        "Flamingo", "Koala", "Peacock", "Camel", "Hedgehog", "Eagle"
    ],
    "Places": [
        "Airport", "Hospital", "Library", "Beach", "Museum", "Cinema",
        "Amusement Park", "Restaurant", "School", "Aquarium", "Stadium",
        "Supermarket", "Hotel", "Train Station", "Zoo", "Desert", "Space Station"
    ],
    "Technology": [
        "Robot", "Drone", "Virtual Reality", "Laptop", "Smartphone", "Satellite",
        "Keyboard", "Game Controller", "3D Printer", "Microchip", "Camera",
        "Headset", "Power Bank", "Projector", "Smartwatch", "USB Drive"
    ],
    "Sports": [
        "Basketball", "Football", "Tennis", "Swimming", "Skateboarding",
        "Volleyball", "Badminton", "Archery", "Boxing", "Golf", "Cycling",
        "Table Tennis", "Skiing", "Surfing", "Bowling", "Formula One"
    ],
    "Random Mix": []
}
WORDS["Random Mix"] = list(dict.fromkeys(sum((v for k, v in WORDS.items() if k != "Random Mix"), [])))

BG = "#0b1020"
PANEL = "#141c31"
PANEL_2 = "#1b2740"
TEXT = "#f3f6ff"
MUTED = "#9aa8c7"
ACCENT = "#8b7cff"
ACCENT_HOVER = "#7667ef"
GREEN = "#42c99a"
RED = "#ff6b7a"


class UndercoverApp:
    def __init__(self, root):
        self.root = root
        self.root.title("UNDERCOVER — The Word Game")
        self.root.geometry("900x680")
        self.root.minsize(760, 600)
        self.root.configure(bg=BG)
        self.players = []
        self.roles = []
        self.secret_word = ""
        self.order = []
        self.current_index = 0
        self.revealed = False
        self.impostor_count = 1
        self.category = "Random Mix"
        self.custom_words = []
        self.build_setup()

    def add_player(self):
        name = self.name_entry.get().strip()
        if not name:
            return
        if name.lower() in [p.lower() for p in self.players]:
            messagebox.showwarning("Already added", "That player name is already in the list.")
            return
        if len(self.players) >= 20:
            messagebox.showwarning("Player limit", "This game supports up to 20 players.")
            return
        self.players.append(name)
        self.refresh_players()
        self.name_entry.delete(0, "end")
        self.name_entry.insert(0, f"Player {len(self.players) + 1}")

    def build_setup(self):
        self.clear()
        self.heading("Set up your game", "One phone. One secret word. One sneaky impostor.")
        content = self.frame(self.root)
        content.pack(fill="both", expand=True, padx=42, pady=(0, 28))

        left = self.frame(content)
        left.pack(side="left", fill="both", expand=True, padx=(0, 12))
        right = self.frame(content)
        right.pack(side="left", fill="both", expand=True, padx=(12, 0))

        self.label(left, "01  PLAYERS", 10, MUTED, "bold").pack(anchor="w", padx=22, pady=(20, 8))
        self.label(left, "Add everyone playing", 16, TEXT, "bold").pack(anchor="w", padx=22)
        self.name_entry = tk.Entry(left, bg=PANEL_2, fg=TEXT, insertbackground=TEXT,
                                   relief="flat", font=("Segoe UI", 12))
        self.name_entry.pack(fill="x", padx=22, pady=(14, 8), ipady=10)
        self.name_entry.insert(0, "Player 1")
        self.button(left, "＋  Add player", self.add_player, False).pack(anchor="w", padx=22)
        self.players_list = tk.Listbox(left, bg=PANEL_2, fg=TEXT, selectbackground=ACCENT,
                                       relief="flat", font=("Segoe UI", 11), height=8,
                                       highlightthickness=0)
        self.players_list.pack(fill="both", expand=True, padx=22, pady=14)
        self.refresh_players()
        self.label(left, "Minimum 3 players • 3–12 recommended", 9, MUTED).pack(anchor="w", padx=22, pady=(0, 18))

        self.label(right, "02  GAME SETTINGS", 10, MUTED, "bold").pack(anchor="w", padx=22, pady=(20, 8))
        self.label(right, "Number of impostors", 13, TEXT, "bold").pack(anchor="w", padx=22)
        self.impostor_var = tk.IntVar(value=1)
        impostor_row = self.frame(right)
        impostor_row.pack(fill="x", padx=22, pady=(8, 18))
        for n in (1, 2, 3):
            tk.Radiobutton(impostor_row, text=str(n), variable=self.impostor_var, value=n,
                           bg=PANEL, fg=TEXT, selectcolor=PANEL_2, activebackground=PANEL,
                           activeforeground=TEXT, font=("Segoe UI", 11)).pack(side="left", padx=(0, 18))
        self.label(right, "Word category", 13, TEXT, "bold").pack(anchor="w", padx=22)
        self.category_var = tk.StringVar(value="Random Mix")
        menu = tk.OptionMenu(right, self.category_var, *WORDS.keys())
        menu.configure(bg=PANEL_2, fg=TEXT, activebackground=PANEL_2, activeforeground=TEXT,
                       relief="flat", highlightthickness=0, font=("Segoe UI", 11))
        menu["menu"].configure(bg=PANEL_2, fg=TEXT, activebackground=ACCENT)
        menu.pack(fill="x", padx=22, pady=(8, 18), ipady=5)
        self.label(right, "Custom words (optional)", 13, TEXT, "bold").pack(anchor="w", padx=22)
        self.label(right, "Add your own words, separated by commas.", 9, MUTED).pack(anchor="w", padx=22, pady=(3, 7))
        self.custom_entry = tk.Entry(right, bg=PANEL_2, fg=TEXT, insertbackground=TEXT,
                                     relief="flat", font=("Segoe UI", 10))
        self.custom_entry.pack(fill="x", padx=22, ipady=10)
        self.label(right, "Custom words are added to the selected category.", 9, MUTED,
                   wraplength=300, justify="left").pack(anchor="w", padx=22, pady=(8, 20))
        self.button(right, "START GAME  →", self.start_game, True).pack(fill="x", padx=22, side="bottom", pady=(0, 20))
        self.label(right, "Pass the device only when the screen says so.", 9, MUTED).pack(anchor="w", padx=22, side="bottom", pady=(0, 12))

    def button(self, parent, text, command, primary=True, width=None):
        color = ACCENT if primary else PANEL_2
        hover = ACCENT_HOVER if primary else "#263654"
        b = tk.Button(parent, text=text, command=command, bg=color, fg=TEXT,
                      activebackground=hover, activeforeground=TEXT, relief="flat",
                      bd=0, cursor="hand2", font=("Segoe UI", 11, "bold"),
                      padx=20, pady=12, width=width)
        b.bind("<Enter>", lambda e: b.configure(bg=hover))
        b.bind("<Leave>", lambda e: b.configure(bg=color))
        return b

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def frame(self, parent, **kwargs):
        return tk.Frame(parent, bg=kwargs.get("bg", PANEL), **{k: v for k, v in kwargs.items() if k != "bg"})

    def heading(self, title, subtitle):
        top = self.frame(self.root, bg=BG)
        top.pack(fill="x", padx=42, pady=(30, 18))
        self.label(top, "UNDERCOVER", 10, ACCENT, "bold").pack(anchor="w")
        self.label(top, title, 27, TEXT, "bold").pack(anchor="w", pady=(5, 2))
        self.label(top, subtitle, 11, MUTED).pack(anchor="w")

    def label(self, parent, text, size=12, color=TEXT, weight="normal", **kwargs):
        return tk.Label(parent, text=text, bg=kwargs.pop("bg", parent.cget("bg")), fg=color,
                        font=("Segoe UI", size, weight), **kwargs)

    def next_player(self):
        self.current_index += 1
        if self.current_index < len(self.players):
            self.show_pass_screen()
        else:
            self.show_discussion()

    def refresh_players(self):
        if not hasattr(self, "players_list"):
            return
        self.players_list.delete(0, "end")
        for i, name in enumerate(self.players, 1):
            self.players_list.insert("end", f"{i:02d}   {name}")

    def reveal_word(self):
        self.clear()
        self.heading("Your secret", "Memorize it. Do not say the word out loud.")
        card = self.frame(self.root)
        card.pack(expand=True, fill="both", padx=110, pady=(0, 60))
        idx = self.order[self.current_index]
        role = self.roles[idx]
        is_impostor = role == "IMPOSTOR"
        self.label(card, self.players[idx].upper(), 10, MUTED, "bold").pack(pady=(55, 12))
        self.label(card, "IMPOSTOR" if is_impostor else role, 32,
                   RED if is_impostor else GREEN, "bold").pack(pady=8)
        self.label(card, "You have no word. Blend in!" if is_impostor else "You are not the impostor. Keep it secret.",
                   11, MUTED).pack(pady=(3, 30))
        next_text = "HIDE & PASS TO NEXT PLAYER" if self.current_index < len(self.players) - 1 else "HIDE & START DISCUSSION"
        self.button(card, next_text, self.next_player).pack(pady=8)
        self.label(card, "Your word will disappear before the next player sees the screen.", 9, MUTED,
                   wraplength=420).pack(pady=(18, 0))

    def show_discussion(self):
        self.clear()
        self.heading("Discussion time", "Take turns giving a one-word clue. Don't make it too obvious.")
        card = self.frame(self.root)
        card.pack(expand=True, fill="both", padx=110, pady=(0, 60))
        self.label(card, "EVERYONE HAS SEEN THEIR ROLE", 10, ACCENT, "bold").pack(pady=(52, 12))
        self.label(card, "Describe the word", 26, TEXT, "bold").pack(pady=5)
        self.label(card, "Go around the group. Listen carefully to everyone's clues.", 11, MUTED).pack(pady=5)
        self.label(card, f"{len(self.players)} players  •  {self.impostor_count} impostor(s)  •  {self.category}",
                   10, MUTED).pack(pady=(14, 28))
        self.button(card, "GO TO VOTING  →", self.show_vote).pack(pady=8)
        self.button(card, "NEW GAME", self.build_setup, False).pack(pady=8)

    def show_pass_screen(self):
        self.clear()
        self.heading("Pass the phone", "Keep the screen facing you. Don't let anyone peek.")
        card = self.frame(self.root)
        card.pack(expand=True, fill="both", padx=110, pady=(0, 60))
        idx = self.order[self.current_index]
        name = self.players[idx]
        self.label(card, f"PLAYER {self.current_index + 1} OF {len(self.players)}", 10, ACCENT, "bold").pack(pady=(55, 12))
        self.label(card, name, 29, TEXT, "bold").pack(pady=4)
        self.label(card, "Pass the device to this player.", 12, MUTED).pack(pady=(3, 28))
        self.button(card, "I'M READY — SHOW MY WORD", self.reveal_word).pack(pady=8)
        self.label(card, "Make sure nobody else is looking.", 9, MUTED).pack(pady=(18, 0))

    def show_results(self):
        chosen = [self.players[i] for i, v in enumerate(self.vote_vars) if v.get()]
        if not chosen:
            messagebox.showwarning("No votes selected", "Select at least one suspected player.")
            return
        impostors = [self.players[i] for i, role in enumerate(self.roles) if role == "IMPOSTOR"]
        caught = set(chosen) == set(impostors)
        self.clear()
        self.heading("The reveal", "Time to find out who was hiding in plain sight.")
        card = self.frame(self.root)
        card.pack(expand=True, fill="both", padx=110, pady=(0, 60))
        self.label(card, "THE SECRET WORD WAS", 10, MUTED, "bold").pack(pady=(42, 8))
        self.label(card, self.secret_word, 29, GREEN, "bold").pack(pady=3)
        self.label(card, "THE IMPOSTOR" if len(impostors) == 1 else "THE IMPOSTORS", 10, MUTED, "bold").pack(pady=(24, 8))
        self.label(card, ", ".join(impostors), 20, RED, "bold").pack(pady=3)
        self.label(card, "Correctly identified!" if caught else "The group didn't identify every impostor.",
                   12, GREEN if caught else RED, "bold").pack(pady=(18, 24))
        self.label(card, "Your votes: " + ", ".join(chosen), 10, MUTED, wraplength=500).pack(pady=4)
        self.button(card, "PLAY AGAIN", self.build_setup).pack(pady=(25, 8))
        self.button(card, "CLOSE GAME", self.root.destroy, False).pack(pady=5)

    def show_vote(self):
        self.clear()
        self.heading("Who is the impostor?", "Discuss, then select the player or players you suspect.")
        area = self.frame(self.root)
        area.pack(fill="both", expand=True, padx=110, pady=(0, 25))
        self.label(area, "Choose your suspects", 15, TEXT, "bold").pack(anchor="w", pady=(15, 10))
        self.vote_vars = []
        for name in self.players:
            var = tk.BooleanVar(value=False)
            self.vote_vars.append(var)
            tk.Checkbutton(area, text=name, variable=var, bg=PANEL, fg=TEXT,
                           selectcolor=PANEL_2, activebackground=PANEL, activeforeground=TEXT,
                           font=("Segoe UI", 11)).pack(anchor="w", pady=4)
        self.button(area, "REVEAL RESULTS", self.show_results).pack(fill="x", pady=(22, 8))
        self.button(area, "BACK TO DISCUSSION", self.show_discussion, False).pack(fill="x")

    def start_game(self):
        if len(self.players) < 3:
            messagebox.showwarning("Add more players", "You need at least 3 players.")
            return
        count = self.impostor_var.get()
        if count >= len(self.players):
            messagebox.showwarning("Too many impostors", "There must be at least one regular player.")
            return
        custom = [w.strip() for w in self.custom_entry.get().split(",") if w.strip()]
        pool = list(dict.fromkeys(WORDS[self.category_var.get()] + custom))
        if not pool:
            messagebox.showwarning("No words", "Add at least one word.")
            return
        self.secret_word = random.choice(pool)
        self.category = self.category_var.get()
        self.impostor_count = count
        impostors = set(random.sample(range(len(self.players)), count))
        self.roles = ["IMPOSTOR" if i in impostors else self.secret_word for i in range(len(self.players))]
        self.order = list(range(len(self.players)))
        random.shuffle(self.order)
        self.current_index = 0
        self.show_pass_screen()


if __name__ == "__main__":
    window = tk.Tk()
    app = UndercoverApp(window)
    window.mainloop()
