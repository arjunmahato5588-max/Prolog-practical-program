"""Practical 24: Alpha-Beta pruning and comparison with plain Minimax."""

TREE = {
    "A": ["B", "C"], "B": ["D", "E"], "C": ["F", "G"],
    "D": [3, 5], "E": [6, 9], "F": [1, 2], "G": [0, -1]
}

def minimax(node, maximizing, counter):
    counter[0] += 1
    if isinstance(node, int): return node
    values = [minimax(child, not maximizing, counter) for child in TREE[node]]
    return max(values) if maximizing else min(values)

def alpha_beta(node, alpha, beta, maximizing, counter):
    counter[0] += 1
    if isinstance(node, int): return node
    if maximizing:
        value = float("-inf")
        for child in TREE[node]:
            value = max(value, alpha_beta(child, alpha, beta, False, counter))
            alpha = max(alpha, value)
            if alpha >= beta: break
        return value
    value = float("inf")
    for child in TREE[node]:
        value = min(value, alpha_beta(child, alpha, beta, True, counter))
        beta = min(beta, value)
        if beta <= alpha: break
    return value

def main():
    plain_count, pruned_count = [0], [0]
    plain = minimax("A", True, plain_count)
    pruned = alpha_beta("A", float("-inf"), float("inf"), True, pruned_count)
    print("Root minimax value:", plain)
    print("Root alpha-beta value:", pruned)
    print("Nodes visited by Minimax:", plain_count[0])
    print("Nodes visited by Alpha-Beta:", pruned_count[0])
    print("Alpha-Beta returns the same optimal value while potentially visiting fewer nodes.")
if __name__ == "__main__":
    main()
