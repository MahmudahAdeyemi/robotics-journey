# Week 2 — Python tools + linear transformations (21–27 Dec 2026)

## What I did
- Set up a virtual environment (`.venv`), installed NumPy, created `requirements.txt` and `.gitignore`
- Imported my Week 1 `Vector` class from another folder using `sys.path`
- Watched 3Blue1Brown Essence of Linear Algebra, episodes 3–4 (linear transformations, matrix multiplication)
- Built `matrix.py`: `apply(matrix, vector)` and `multiply(A, B)` in plain Python, no NumPy
- Built `transform.py`: reads points from a file, rotates them 90° with my own matrix code, writes the result to a new file
- DSA (dsa-solutions repo): Valid Sudoku, Two Sum II

## What I learned
- A matrix is a record of where î and ĵ land; every other point follows the same recipe: `x × (î's spot) + y × (ĵ's spot)`
- Multiplying matrices combines two transformations into one, and it reads right to left: in `Shear × Rotation`, the rotation happens first
- Order matters: rotate-then-shear and shear-then-rotate give different results
- Four 90° rotations give the identity matrix `[[1, 0], [0, 1]]`, the "do nothing" matrix
- Rows vs columns is a convention, not a setting: my code stores columns as the inner lists, but paper and NumPy use rows
- Reading files with `with open(...)`, cleaning lines with `.strip()`, splitting with `.split(",")`, converting with `float()`
- Writing files with `"w"`: `f.write()` only takes text, and I have to add `"\n"` myself
- Imports from the same folder just work; a different folder needs `sys.path`
- `// 3` turns any Sudoku row or column into a box number
- Two pointers on a sorted list solve Two Sum in O(1) space

## What I got wrong / found tricky
- My first `apply` used `vector[1]` where it needed `vector[0]` for `new_y`. The shear tests still passed because the wrong value was multiplied by 0; only the rotation test exposed it. Lesson: a passing test doesn't prove the code is right
- I was confused when my hand calculations didn't match the code. The cause was rows vs columns: I was reading the Python lists as rows, but they store columns
- Valid Sudoku: I created `rowset` inside the `j` loop (so it was wiped every cell), checked only column 0 with `board[i][0]`, used `== "."` instead of `!= "."`, and my `or` skipped cells it shouldn't have
- Two Sum II: I first reused my Two Sum dictionary solution (O(n) space), then compared the two numbers with each other instead of comparing their sum with the target
- `list(a, b)` crashed: `list()` converts one thing; square brackets build a list from items
- My first `rotated.txt` had brackets in it, because I wrote the whole list into the f-string instead of `point[0]` and `point[1]`

## Next week
- NumPy arrays and matrix operations
- Redo my own `apply` and `multiply` with NumPy and check they give the same answers
- 3Blue1Brown episodes 5–7: determinant, inverse, rank