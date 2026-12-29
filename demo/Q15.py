"""Practical 15: First-order logic unification and resolution (propositional clauses)."""

def unify(x, y, subst=None):
    """Unify two terms represented as strings; variables start with uppercase."""
    subst = {} if subst is None else dict(subst)
    while x in subst: x = subst[x]
    while y in subst: y = subst[y]
    if x == y: return subst
    if x[:1].isupper(): subst[x] = y; return subst
    if y[:1].isupper(): subst[y] = x; return subst
    return None

def resolve(c1, c2):
    """Resolve two clauses represented as sets of signed literals, e.g. P or ~P."""
    resolvents = []
    for lit in c1:
        complement = lit[1:] if lit.startswith("~") else "~" + lit
        if complement in c2:
            resolvents.append((set(c1) - {lit}) | (set(c2) - {complement}))
    return resolvents

def main():
    print("UNIFICATION")
    print("unify(John, X) ->", unify("John", "X"))
    print("unify(X, Y) ->", unify("X", "Y"))
    print("\nRESOLUTION REFUTATION")
    print("Knowledge: P -> Q, P. Goal: Q")
    # CNF clauses: (~P OR Q), P, and negated goal (~Q)
    clauses = [{ "~P", "Q" }, {"P"}, {"~Q"}]
    print("Initial clauses:", clauses)
    # Resolve (~P OR Q) with P -> Q; then Q with ~Q -> empty clause.
    first = resolve(clauses[0], clauses[1])[0]
    print("Resolve (~P OR Q) with P:", first)
    second = resolve(first, clauses[2])[0]
    print("Resolve", first, "with ~Q:", second)
    print("Empty clause obtained:", not second)
    print("Therefore the goal Q is proved by refutation.")
if __name__ == "__main__":
    main()
