"""Practical 18: IF-THEN expert system for basic car fault diagnosis."""

RULES = [
    ({"engine_wont_start", "lights_dim"}, "Possible weak or discharged battery."),
    ({"engine_wont_start", "clicking_sound"}, "Possible battery or starter circuit issue."),
    ({"engine_overheating", "coolant_low"}, "Possible coolant leak or low coolant."),
    ({"engine_overheating", "coolant_normal"}, "Cooling fan, thermostat, or radiator may need inspection."),
    ({"brake_noise"}, "Brake pads or related brake components may need inspection."),
    ({"poor_mileage", "tyre_pressure_low"}, "Incorrect tyre pressure may be contributing."),
]

def diagnose(symptoms):
    return [advice for conditions, advice in RULES if conditions <= symptoms]

def main():
    print("Car Fault Diagnosis Expert System")
    print("Symptoms: engine_wont_start, lights_dim, clicking_sound, engine_overheating,")
    print("coolant_low, coolant_normal, brake_noise, poor_mileage, tyre_pressure_low")
    entered = input("Enter observed symptoms separated by commas: ").lower()
    symptoms = {s.strip() for s in entered.split(",") if s.strip()}
    findings = diagnose(symptoms)
    print("\nDiagnosis:")
    if findings:
        for item in findings: print("-", item)
    else:
        print("- No matching rule. A qualified mechanic should inspect the vehicle.")
    print("This educational system is not a substitute for professional diagnosis.")
if __name__ == "__main__":
    main()
