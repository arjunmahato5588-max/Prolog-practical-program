"""Practical 19: Bayes' theorem for a diagnostic scenario."""

def bayes(prior, sensitivity, false_positive_rate):
    numerator = sensitivity * prior
    denominator = numerator + false_positive_rate * (1 - prior)
    return numerator / denominator if denominator else 0.0

def main():
    # Example assumptions: disease prevalence 1%, test sensitivity 95%,
    # false-positive rate 5%. These are sample values, not medical estimates.
    prior = 0.01
    sensitivity = 0.95
    false_positive = 0.05
    posterior = bayes(prior, sensitivity, false_positive)
    print("Bayes' Theorem - Illustrative Diagnostic Example")
    print(f"P(Disease) = {prior:.2%}")
    print(f"P(Positive | Disease) = {sensitivity:.2%}")
    print(f"P(Positive | No Disease) = {false_positive:.2%}")
    print(f"P(Disease | Positive) = {posterior:.2%}")
if __name__ == "__main__":
    main()
