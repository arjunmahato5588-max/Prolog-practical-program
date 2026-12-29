"""Practical 25: Naive Bayes classifier from a small categorical dataset."""

DATA = [
    ({"outlook":"sunny","wind":"weak"}, "no"),
    ({"outlook":"sunny","wind":"strong"}, "no"),
    ({"outlook":"overcast","wind":"weak"}, "yes"),
    ({"outlook":"rainy","wind":"weak"}, "yes"),
    ({"outlook":"rainy","wind":"strong"}, "no"),
    ({"outlook":"overcast","wind":"strong"}, "yes"),
    ({"outlook":"sunny","wind":"weak"}, "no"),
    ({"outlook":"rainy","wind":"weak"}, "yes"),
]

def train(data):
    classes = sorted({label for _, label in data})
    features = sorted(data[0][0])
    model = {}
    for cls in classes:
        rows = [x for x, y in data if y == cls]
        model[cls] = {"prior": len(rows)/len(data), "features": {}}
        for feature in features:
            values = {x[feature] for x, _ in data}
            counts = {v: sum(x[feature] == v for x in rows) for v in values}
            model[cls]["features"][feature] = (counts, len(values), len(rows))
    return model

def predict(model, sample):
    scores = {}
    for cls, info in model.items():
        score = info["prior"]
        for feature, value in sample.items():
            counts, k, n = info["features"][feature]
            score *= (counts.get(value, 0) + 1) / (n + k)  # Laplace smoothing
        scores[cls] = score
    return max(scores, key=scores.get), scores

def main():
    model = train(DATA)
    sample = {"outlook":"rainy", "wind":"strong"}
    label, scores = predict(model, sample)
    print("Training examples:", len(DATA))
    print("Test sample:", sample)
    print("Class scores:", scores)
    print("Predicted class:", label)
if __name__ == "__main__":
    main()
