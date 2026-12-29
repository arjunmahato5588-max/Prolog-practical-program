"""Practical 27: Student exam outcome prediction from attendance and internal marks."""

def predict(attendance, internal):
    if attendance >= 75 and internal >= 40:
        return "Likely to pass"
    if attendance >= 75 and internal >= 30:
        return "Borderline - needs improvement"
    return "At risk - seek academic support"

def main():
    try:
        attendance = float(input("Enter attendance percentage: "))
        internal = float(input("Enter internal assessment marks (out of 50): "))
        if not 0 <= attendance <= 100 or not 0 <= internal <= 50: raise ValueError
    except ValueError:
        print("Enter attendance 0-100 and internal marks 0-50.")
        return
    print("Prediction:", predict(attendance, internal))
    print("Note: This is a simple illustrative rule-based prediction, not a final result.")
if __name__ == "__main__":
    main()
