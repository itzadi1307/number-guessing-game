import tkinter as tk
from tkinter import messagebox
import random
import winsound
import math

# -------- SOUND --------
def play_sound(sound):
    try:
        winsound.PlaySound(sound, winsound.SND_ASYNC)
    except:
        pass

# -------- FIREWORKS (WIN) --------
class Particle:
    def __init__(self, canvas, x, y, color):
        self.canvas = canvas
        self.angle = random.uniform(0, 2 * math.pi)
        self.speed = random.uniform(3, 7)
        self.life = 20

        self.id = canvas.create_oval(
            x, y, x + 5, y + 5,
            fill=color,
            outline=""
        )

    def move(self):
        if self.life <= 0:
            self.canvas.delete(self.id)
            return

        dx = self.speed * math.cos(self.angle)
        dy = self.speed * math.sin(self.angle)

        self.canvas.move(self.id, dx, dy)

        self.life -= 1

        self.canvas.after(50, self.move)

def fireworks():
    colors = ["red", "yellow", "blue", "orange", "white", "pink"]

    for _ in range(5):
        x = random.randint(100, 300)
        y = random.randint(50, 200)

        color = random.choice(colors)

        particles = [
            Particle(canvas, x, y, color)
            for _ in range(25)
        ]

        for p in particles:
            p.move()

# -------- GLASS SHATTER (LOSE) --------
def glass_shatter():
    canvas.delete("all")

    center_x = 190
    center_y = 100

    # Crack lines
    for _ in range(12):
        x = random.randint(0, 380)
        y = random.randint(0, 200)

        canvas.create_line(
            center_x,
            center_y,
            x,
            y,
            fill="white",
            width=2
        )

    # Glass shards
    shards = []

    for _ in range(25):
        x = center_x + random.randint(-30, 30)
        y = center_y + random.randint(-30, 30)

        shard = canvas.create_polygon(
            x, y,
            x + random.randint(5, 15),
            y + random.randint(5, 15),
            x - random.randint(5, 15),
            y + random.randint(5, 15),
            fill="lightblue",
            outline="white"
        )

        dx = random.uniform(-5, 5)
        dy = random.uniform(2, 8)

        shards.append((shard, dx, dy))

    def animate():
        for shard, dx, dy in shards:
            canvas.move(shard, dx, dy)

        root.after(50, animate)

    animate()

    # Window shake effect
    def shake(count=0):
        if count > 12:
            return

        x = root.winfo_x()
        y = root.winfo_y()

        root.geometry(
            f"+{x + random.randint(-8,8)}+{y + random.randint(-8,8)}"
        )

        root.after(40, lambda: shake(count + 1))

    shake()

# -------- PLAY AGAIN --------
def ask_play_again():
    answer = messagebox.askyesno(
        "Game Over",
        "Do you want to play again?"
    )

    if answer:
        enable_game()
        new_game()
    else:
        root.destroy()

# -------- GAME LOGIC --------
def new_game():
    global secret_number, attempts

    # Random number between 1 and 100
    secret_number = random.randint(1, 100)

    attempts = 0

    result_label.config(
        text="Guess a number between 1 and 100",
        fg="black"
    )

    attempts_label.config(
        text=f"Attempts left: {max_attempts}"
    )

    entry.delete(0, tk.END)

    canvas.delete("all")

def check_guess():
    global attempts

    try:
        guess = int(entry.get())

    except ValueError:
        result_label.config(
            text="❌ Enter a valid number!",
            fg="red"
        )
        return

    # Restrict input to 1 - 100
    if guess < 1 or guess > 100:
        result_label.config(
            text="⚠ Enter number only between 1 and 100!",
            fg="red"
        )
        entry.delete(0, tk.END)
        return

    play_sound("click.wav")

    attempts += 1

    if guess == secret_number:
        result_label.config(
            text="🎉 YOU WON!",
            fg="green"
        )

        play_sound("win.wav")

        fireworks()

        disable_game()

        root.after(1500, ask_play_again)

    elif attempts >= max_attempts:
        result_label.config(
            text=f"💥 YOU LOST! Number was {secret_number}",
            fg="red"
        )

        play_sound("lose.wav")

        glass_shatter()

        disable_game()

        root.after(1500, ask_play_again)

    elif guess < secret_number:
        result_label.config(
            text="📉 Too Low!",
            fg="blue"
        )

    else:
        result_label.config(
            text="📈 Too High!",
            fg="blue"
        )

    attempts_label.config(
        text=f"Attempts left: {max_attempts - attempts}"
    )

    entry.delete(0, tk.END)

def disable_game():
    submit_btn.config(state="disabled")

def enable_game():
    submit_btn.config(state="normal")

# -------- UI --------
root = tk.Tk()

root.title("🎮 Number Guessing Game")

root.geometry("400x400")

root.config(bg="#f0f8ff")

max_attempts = 7

title_label = tk.Label(
    root,
    text="Number Guessing Game",
    font=("Arial", 16, "bold"),
    bg="#f0f8ff"
)

title_label.pack(pady=10)

entry = tk.Entry(
    root,
    font=("Arial", 14)
)

entry.pack(pady=10)

submit_btn = tk.Button(
    root,
    text="Guess",
    font=("Arial", 12),
    command=check_guess
)

submit_btn.pack()

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 12),
    bg="#f0f8ff"
)

result_label.pack(pady=10)

attempts_label = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    bg="#f0f8ff"
)

attempts_label.pack()

canvas = tk.Canvas(
    root,
    width=380,
    height=200,
    bg="black"
)

canvas.pack(pady=10)

new_game()

root.mainloop()