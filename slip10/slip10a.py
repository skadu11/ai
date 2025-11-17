from itertools import permutations

def is_valid_solution(t, w, o, f, u, r):
    # Calculate TWO + TWO
    two = t * 100 + w * 10 + o
    four = f * 1000 + o * 100 + u * 10 + r
    return (two + two) == four

def solve_cryptarithmetic():
    # Letters in the problem
    letters = 'TWOFRU'

    # Generate all permutations of digits 0-9 for the letters
    for perm in permutations(range(10), len(letters)):
        # Map letters to digits
        t, w, o, f, u, r = perm

        # Ensure T and F are not zero (as they are leading digits)
        if t == 0 or f == 0:
            continue

        # Check if the current mapping is a valid solution
        if is_valid_solution(t, w, o, f, u, r):
            print(f"T = {t}, W = {w}, O = {o}, F = {f}, U = {u}, R = {r}")

def main():
    solve_cryptarithmetic()

if __name__ == "__main__":
    main()

