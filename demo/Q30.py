"""Practical 30: Rule-based loan approval classifier and evaluation metrics."""

DATA = [
    # (income in thousands, credit score, approved)
    (45, 720, 1), (30, 610, 0), (80, 760, 1), (25, 580, 0),
    (60, 690, 1), (35, 630, 0), (90, 800, 1), (50, 650, 1),
    (28, 590, 0), (72, 710, 1), (40, 620, 0), (65, 680, 1),
]

def classify(income, credit_score):
    # Simple classroom rule, not a real lending policy.
    return 1 if income >= 50 and credit_score >= 650 else 0

def metrics(actual, predicted):
    tp = sum(a == 1 and p == 1 for a, p in zip(actual, predicted))
    tn = sum(a == 0 and p == 0 for a, p in zip(actual, predicted))
    fp = sum(a == 0 and p == 1 for a, p in zip(actual, predicted))
    fn = sum(a == 1 and p == 0 for a, p in zip(actual, predicted))
    precision = tp/(tp+fp) if tp+fp else 0
    recall = tp/(tp+fn) if tp+fn else 0
    f1 = 2*precision*recall/(precision+recall) if precision+recall else 0
    return tp, tn, fp, fn, precision, recall, f1

def main():
    actual = [row[2] for row in DATA]
    predicted = [classify(row[0], row[1]) for row in DATA]
    tp, tn, fp, fn, precision, recall, f1 = metrics(actual, predicted)
    print("Rule-based Loan Approval Demo")
    print("Rule: approve if income >= 50 (thousand) and credit score >= 650.")
    print(f"TP={tp}, TN={tn}, FP={fp}, FN={fn}")
    print(f"Precision: {precision:.2%}")
    print(f"Recall:    {recall:.2%}")
    print(f"F1-score:  {f1:.2%}")
    print("Educational demonstration only; real loan decisions require fair, lawful assessment.")
if __name__ == "__main__":
    main()
