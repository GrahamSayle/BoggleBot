import tkinter as tk
from tkinter import ttk
import marisa_trie
from random import randint

# -------------------- dictionary --------------------
with open("words.txt", "r", encoding="utf-8") as f:
    words = [line.strip().lower() for line in f if line.strip()]
    words = [w for w in words if len(w) > 3]

dictionary_trie = marisa_trie.Trie(words)

def generate_board():
    board = []
    dice = [
        "AAEEGN", "ABBJOO", "ACHOPS", "AFFKPS",
        "AOOTTW", "CIMOTU", "DEILRX", "DELRVY",
        "DISTTY", "EEGHNW", "EEINSU", "EHRTVW",
        "EIOSST", "ELRTTY", "HIMNUQ", "HLNNRZ"]

    row = []
    for i in range(16):
        num = randint(0, len(dice) - 1)
        die = dice.pop(num)
        side = die[randint(0, 5)]
        if side == 'Q':
            side = 'QU'
        row.append(side)

        if len(row) == 4:
            board.append(row)
            row = []



    return board

# -------------------- solver --------------------
def find_words_in_grid(letter_grid, dictionary_trie):
    num_rows = len(letter_grid)
    num_cols = len(letter_grid[0])
    found_words = set()

    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]

    def dfs(r, c, prefix):
        if letter_grid[r][c] == 'qu':
            prefix += 'qu'
        else:
            prefix += letter_grid[r][c]

        if not dictionary_trie.has_keys_with_prefix(prefix):
            return

        if prefix in dictionary_trie:
            found_words.add(prefix)

        temp = letter_grid[r][c]
        letter_grid[r][c] = None

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < num_rows and 0 <= nc < num_cols and letter_grid[nr][nc]:
                dfs(nr, nc, prefix)

        letter_grid[r][c] = temp

    for r in range(num_rows):
        for c in range(num_cols):
            dfs(r, c, "")

    return found_words

board = generate_board()

# -------------------- GUI --------------------
BOARD_SIZE = 4

root = tk.Tk()
root.title("Boggle Solver")

frame = ttk.Frame(root, padding=10)
frame.grid()

# allow grid resizing
for r in range(BOARD_SIZE):
    frame.grid_rowconfigure(r, weight=1)
frame.grid_columnconfigure(BOARD_SIZE, weight=1)

board_labels = []

def draw_board():
    for r in range(BOARD_SIZE):
        for c in range(BOARD_SIZE):
            board_labels[r][c].config(text=board[r][c])

def lowercase_board():
    return [[cell.lower() for cell in row] for row in board]

# ----- board display -----
for r in range(BOARD_SIZE):
    row_labels = []
    for c in range(BOARD_SIZE):
        lbl = ttk.Label(
            frame,
            text=board[r][c],
            width=5,
            anchor="center",
            relief="ridge",
            font=("Arial", 40, "bold"),
            padding=(20, 20)
        )
        lbl.grid(row=r, column=c, padx=3, pady=3, sticky="nsew")
        row_labels.append(lbl)
    board_labels.append(row_labels)

# ----- show words toggle -----
show_words = tk.BooleanVar(value=True)
toggle = ttk.Checkbutton(
    frame,
    text="Show found words",
    variable=show_words
)
toggle.grid(row=BOARD_SIZE, column=0, columnspan=BOARD_SIZE, pady=(5, 0))

# ----- output box -----
output = tk.Text(frame, width=30)
output.grid(
    row=0,
    column=BOARD_SIZE,
    rowspan=BOARD_SIZE,
    padx=10,
    sticky="nsew"
)

# ----- solve -----
def solve():
    output.delete("1.0", tk.END)

    words = sorted(
        find_words_in_grid(lowercase_board(), dictionary_trie),
        key=len,
        reverse=True
    )

    if show_words.get():
        for w in words:
            output.insert(tk.END, w + "\n")
    else:
        output.insert(tk.END, f"{len(words)} words found")

# ----- regenerate -----
def regenerate():
    global board
    board = generate_board()
    draw_board()
    output.delete("1.0", tk.END)

# ----- buttons -----
solve_btn = ttk.Button(frame, text="Solve", command=solve)
solve_btn.grid(row=BOARD_SIZE + 1, column=0, columnspan=2, pady=10)

regen_btn = ttk.Button(frame, text="Regenerate Board", command=regenerate)
regen_btn.grid(row=BOARD_SIZE + 1, column=2, columnspan=2, pady=10)

root.mainloop()
