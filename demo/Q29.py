"""Practical 29: Classifier accuracy from TP, TN, FP and FN."""

def calculate_metrics(tp, tn, fp, fn):
    total = tp + tn + fp + fn
    return 0.0 if total == 0 else (tp + tn) / total * 100

def main():
    try:
        tp = int(input("True Positive (TP): "))
        tn = int(input("True Negative (TN): "))
        fp = int(input("False Positive (FP): "))
        fn = int(input("False Negative (FN): "))
        if min(tp, tn, fp, fn) < 0: raise ValueError
    except ValueError:
        print("Please enter non-negative whole numbers.")
        return
    accuracy = calculate_metrics(tp, tn, fp, fn)
    print(f"Total predictions: {tp+tn+fp+fn}")
    print(f"Accuracy = (TP + TN) / (TP + TN + FP + FN) × 100")
    print(f"Accuracy = {accuracy:.2f}%")
if __name__ == "__main__":
    main()
