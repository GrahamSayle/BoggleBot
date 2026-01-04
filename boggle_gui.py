import tkinter as tk
from tkinter import ttk
import marisa_trie

# -------------------- dictionary --------------------
with open("words.txt", "r", encoding="utf-8") as f:
    words = [line.strip().lower() for line in f if line.strip()]
    words = [w for w in words if len(w) > 3]

dictionary_trie = marisa_trie.Trie(words)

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

# -------------------- GUI --------------------
BOARD_SIZE = 4

root = tk.Tk()
root.title("Boggle Solver")

entries = []

frame = ttk.Frame(root, padding=10)
frame.grid()

# grid input
for r in range(BOARD_SIZE):
    row_entries = []
    for c in range(BOARD_SIZE):
        e = ttk.Entry(frame, width=4, justify="center")
        e.grid(row=r, column=c, padx=3, pady=3)
        row_entries.append(e)
    entries.append(row_entries)

# output box
output = tk.Text(frame, width=30, height=15)
output.grid(row=0, column=BOARD_SIZE, rowspan=BOARD_SIZE, padx=10)

def solve():
    board = []
    for r in range(BOARD_SIZE):
        row = []
        for c in range(BOARD_SIZE):
            val = entries[r][c].get().strip().lower()
            row.append(val if val else "")
        board.append(row)

    words = sorted(
        find_words_in_grid(board, dictionary_trie),
        key=len,
        reverse=True
    )

    output.delete("1.0", tk.END)
    for w in words:
        output.insert(tk.END, w + "\n")

solve_btn = ttk.Button(frame, text="Solve", command=solve)
solve_btn.grid(row=BOARD_SIZE, column=0, columnspan=BOARD_SIZE, pady=10)

root.mainloop()
