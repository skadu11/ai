Q.2) Write a Python program for the following Cryptorithmetic problems
CROSS+ROADS = DANGER

from itertools import permutations
def solve_cryptarithmetic():
    for perm in permutations(range(10), 8):
        c, r, o, s, a, d, n, g, e = perm
        cross = 10000 * c + 1000 * r + 100 * o + 10 * s + s
        roads = 10000 * r + 1000 * o + 100 * a + 10 * d + s
        danger = 100000 * d + 10000 * a + 1000 * n + 100 * g + 10 * e + r
        if cross + roads == danger:
            return {'C': c, 'R': r, 'O': o, 'S': s, 'A': a, 'D': d, 'N': n, 'G': g, 'E': e}
    return None
if __name__ == "__main__":
    solution = solve_cryptarithmetic()
    if solution:
        print("Solution found:")
        print(f"  {solution['C']} {solution['R']} {solution['O']} {solution['S']} {solution['S']}")
        print(f" +{solution['R']} {solution['O']} {solution['A']} {solution['D']} {solution['S']}")
        print(" --------------------")
        print(f" {solution['D']} {solution['A']} {solution['N']} {solution['G']} {solution['E']} {solution['R']}")
    else:
        print("No solution found.")
