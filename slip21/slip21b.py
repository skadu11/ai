Q.2)Write a Python program for the following Cryptarithmetic problems. [ 20 Marks ]
GO + TO = OUT

from itertools import permutations
def solve_cryptarithmetic():
    for perm in permutations(range(10), 5):
        g, o, t, u = perm
        go = 10 * g + o
        to = 10 * t + o
        out = 100 * o + 10 * u + t
        if go + to == out:
            return {'G': g, 'O': o, 'T': t, 'U': u}
    return None
if __name__ == "__main__":
    solution = solve_cryptarithmetic()
    if solution:
        print("Solution found:")
        print(f"   {solution['G']} {solution['O']}")
        print(f" + {solution['T']} {solution['O']}")
        print(f" ___________")
        print(f"   {solution['O']} {solution['U']} {solution['T']}")
    else:
        print("No solution found.")

