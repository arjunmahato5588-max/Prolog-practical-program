"""Practical 28: Demonstrate bias-variance behaviour using polynomial models.

Uses a deterministic synthetic dataset and least-squares polynomial fitting.
Lower degree can underfit; high degree can be sensitive to the training sample.
"""

import random

def solve_linear(a, b):
    n = len(b)
    a = [row[:] + [b[i]] for i, row in enumerate(a)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(a[r][col]))
        a[col], a[pivot] = a[pivot], a[col]
        if abs(a[col][col]) < 1e-12:
            raise ValueError("Singular matrix")
        div = a[col][col]
        for j in range(col, n+1): a[col][j] /= div
        for r in range(n):
            if r != col:
                factor = a[r][col]
                for j in range(col, n+1): a[r][j] -= factor*a[col][j]
    return [a[i][n] for i in range(n)]

def fit_poly(xs, ys, degree):
    # Normal equations with a tiny ridge term for numerical stability.
    p = degree + 1
    matrix = [[sum(x**(i+j) for x in xs) for j in range(p)] for i in range(p)]
    vector = [sum(y*(x**i) for x, y in zip(xs, ys)) for i in range(p)]
    for i in range(1, p): matrix[i][i] += 1e-8
    return solve_linear(matrix, vector)

def predict(coef, x):
    return sum(c*x**i for i, c in enumerate(coef))

def mse(coef, xs, ys):
    return sum((predict(coef, x)-y)**2 for x, y in zip(xs, ys))/len(xs)

def main():
    rng = random.Random(7)
    xs = [i/10 for i in range(-10, 11)]
    ys = [x*x + rng.uniform(-0.35, 0.35) for x in xs]
    train_x, train_y = xs[::2], ys[::2]
    test_x, test_y = xs[1::2], ys[1::2]
    print("Polynomial degree | Training MSE | Test MSE")
    for degree in (1, 2, 5, 9):
        try:
            coef = fit_poly(train_x, train_y, degree)
            print(f"{degree:16} | {mse(coef, train_x, train_y):12.4f} | {mse(coef, test_x, test_y):8.4f}")
        except ValueError as exc:
            print(degree, "could not be fitted:", exc)
    print("Interpretation: very simple models may underfit; very complex models may overfit.")
if __name__ == "__main__":
    main()
