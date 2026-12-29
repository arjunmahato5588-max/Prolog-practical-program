"""Practical 17: Rule-based legal eligibility checker (illustrative rules only)."""

def check_eligibility(age, has_valid_license=False, has_work_permit=False):
    results = {
        "Voting (illustrative age rule)": age >= 18,
        "Driving (age + valid license required)": age >= 18 and has_valid_license,
        "Employment (age + required permission)": age >= 18 or has_work_permit,
    }
    return results

def main():
    try:
        age = int(input("Enter age in years: "))
        if age < 0: raise ValueError
    except ValueError:
        print("Please enter a valid non-negative age.")
        return
    license_answer = input("Do you have a valid driving license? (yes/no): ").strip().lower()
    permit_answer = input("Do you have required work permission? (yes/no): ").strip().lower()
    results = check_eligibility(age, license_answer == "yes", permit_answer == "yes")
    print("\nRule-based result (educational example, not legal advice):")
    for activity, eligible in results.items():
        print(f"{activity}: {'Eligible under this example' if eligible else 'Not eligible under this example'}")
    print("Actual legal requirements depend on jurisdiction and applicable law.")
if __name__ == "__main__":
    main()
