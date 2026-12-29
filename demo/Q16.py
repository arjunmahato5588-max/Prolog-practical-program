"""Practical 16: Semantic network and forward chaining inference."""

FACTS = {
    ("is_a", "robin", "bird"),
    ("is_a", "bird", "animal"),
    ("has_property", "bird", "wings"),
}
RULES = [
    # If X is a bird, X is an animal.
    (("is_a", "X", "bird"), ("is_a", "X", "animal")),
    (("is_a", "X", "bird"), ("has_property", "X", "wings")),
    (("is_a", "X", "animal"), ("needs", "X", "food")),
]

def forward_chain(facts):
    facts = set(facts)
    changed = True
    while changed:
        changed = False
        for premise, conclusion in RULES:
            relation, subject, obj = premise
            candidates = [f for f in facts if f[0] == relation and f[2] == obj]
            for fact in candidates:
                inferred = (conclusion[0], fact[1], conclusion[2])
                if inferred not in facts:
                    facts.add(inferred)
                    changed = True
    return facts

def main():
    print("Initial semantic network:")
    for fact in sorted(FACTS): print(fact)
    inferred = forward_chain(FACTS)
    print("\nFacts after forward chaining:")
    for fact in sorted(inferred): print(fact)
if __name__ == "__main__":
    main()
