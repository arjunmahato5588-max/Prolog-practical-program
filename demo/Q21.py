"""Practical 21: Uncertain reasoning using confidence factors."""

RULES = [
    ({"dark_clouds", "high_humidity"}, ("rain", 0.80)),
    ({"strong_wind", "dark_clouds"}, ("storm", 0.65)),
    ({"high_temperature"}, ("hot_weather", 0.90)),
]

def infer(observations):
    outcomes = {}
    for conditions, (conclusion, confidence) in RULES:
        if conditions <= observations:
            # Combine independent supporting confidence values:
            old = outcomes.get(conclusion, 0.0)
            outcomes[conclusion] = 1 - (1-old) * (1-confidence)
    return outcomes

def main():
    observations = {"dark_clouds", "high_humidity", "high_temperature"}
    print("Observations:", sorted(observations))
    print("Inferred outcomes:")
    for outcome, confidence in infer(observations).items():
        print(f"{outcome}: confidence = {confidence:.0%}")
if __name__ == "__main__":
    main()
