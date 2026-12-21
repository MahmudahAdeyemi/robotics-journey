# Week 1 — Python + Vectors (12–20 Dec 2026)

## What I did
- Set up the robotics-journey repo
- Python check: second_largest, word_count, comprehensions, apply_twice, Robot class
- Watched 3Blue1Brown Essence of Linear Algebra, episodes 1–2 (vectors, span, basis)
- Built a Vector class: add, scale, length, plus operators (+, *, ==)
- 10 Python idioms exercises: enumerate, zip, unpacking, slicing, sets, sorted with key, dict comprehensions
- DSA (in my dsa-solutions repo): Top K Frequent Elements, Longest Consecutive Sequence

## What I learned
- Return `None` when there's no answer; `raise` when the function is used wrong
- `if __name__ == "__main__":` stops test code running when a file is imported
- `__add__`, `__mul__`, `__rmul__`, `__eq__` let my Vector class work like real maths
- Span: two vectors pointing the same way (linearly dependent) only cover a line
- `zip` silently drops extra items when lists differ in length — `strict=True` makes it fail loudly
- A set gives O(1) lookups, which made Longest Consecutive Sequence O(n)



## Next week
- NumPy arrays and matrix operations
- 3Blue1Brown episodes 3–4: linear transformations and matrix multiplication
- Rotate and scale 2D points using matrices