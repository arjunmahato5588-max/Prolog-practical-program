"""Practical 13: Blocks World - validate on, clear and on_table facts."""

def validate_state(on, on_table, blocks):
    errors = []
    if len(set(blocks)) != len(blocks):
        errors.append("Block names must be unique.")
    if len(on_table) != len(set(on_table)):
        errors.append("A block cannot appear on the table more than once.")
    if set(on_table) - set(blocks):
        errors.append("Unknown block listed in on_table.")
    if set(on.keys()) - set(blocks) or set(on.values()) - set(blocks):
        errors.append("Unknown block in on relation.")
    if set(on.keys()) & set(on_table):
        errors.append("A block cannot be both on another block and on the table.")
    if len(set(on.values())) != len(on.values()):
        errors.append("A block cannot support more than one block in this model.")
    for upper, lower in on.items():
        if upper == lower:
            errors.append(f"{upper} cannot be on itself.")
    # Detect cycles in the support relation.
    for start in on:
        seen, current = set(), start
        while current in on:
            if current in seen:
                errors.append("Cycle detected in stacking relations.")
                break
            seen.add(current)
            current = on[current]
    # Every block must have exactly one support: table or another block.
    supported = set(on.keys()) | set(on_table)
    supported.update(on.values())
    missing = set(blocks) - supported
    if missing:
        errors.append("Blocks without a defined support: " + ", ".join(sorted(missing)))
    clear = set(blocks) - set(on.values())
    return errors, clear

def main():
    blocks = ["A", "B", "C"]
    # B is on A; C is on the table. A and C are clear.
    on = {"B": "A"}
    on_table = ["A", "C"]
    errors, clear = validate_state(on, on_table, blocks)
    print("BLOCKS WORLD STATE")
    print("on:", on)
    print("on_table:", on_table)
    print("clear:", sorted(clear))
    if errors:
        print("INVALID STATE:")
        for error in errors:
            print("-", error)
    else:
        print("VALID STATE: all blocks have a consistent support.")
if __name__ == "__main__":
    main()
