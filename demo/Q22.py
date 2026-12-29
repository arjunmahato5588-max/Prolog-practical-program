"""Practical 22: Simple probabilistic weather prediction from observations."""

def predict_weather(humidity, temperature):
    # Transparent illustrative scoring model, not a trained weather forecast.
    scores = {"Rainy": 0.10, "Cloudy": 0.20, "Sunny": 0.30}
    if humidity >= 80: scores["Rainy"] += 0.60
    elif humidity >= 60: scores["Cloudy"] += 0.35
    else: scores["Sunny"] += 0.35
    if temperature >= 30: scores["Sunny"] += 0.20
    elif temperature <= 18: scores["Cloudy"] += 0.15
    total = sum(scores.values())
    probabilities = {k: v/total for k, v in scores.items()}
    return sorted(probabilities.items(), key=lambda item: item[1], reverse=True)

def main():
    try:
        humidity = float(input("Enter humidity (0-100%): "))
        temperature = float(input("Enter temperature (°C): "))
        if not 0 <= humidity <= 100: raise ValueError
    except ValueError:
        print("Enter a valid humidity (0-100) and numeric temperature.")
        return
    results = predict_weather(humidity, temperature)
    print("\nIllustrative weather probabilities:")
    for label, probability in results: print(f"{label}: {probability:.1%}")
    print("This is a classroom model, not an operational weather forecast.")
if __name__ == "__main__":
    main()
