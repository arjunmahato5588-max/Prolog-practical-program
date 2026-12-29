"""Practical 26: Min-Max scaling and standardization without external libraries."""

def min_max(values):
    low, high = min(values), max(values)
    return [0.0 for _ in values] if high == low else [(x-low)/(high-low) for x in values]

def standardize(values):
    mean = sum(values)/len(values)
    variance = sum((x-mean)**2 for x in values)/len(values)
    std = variance ** 0.5
    return [0.0 for _ in values] if std == 0 else [(x-mean)/std for x in values]

def main():
    data = [150, 160, 165, 170, 180, 190]
    print("Original data:       ", data)
    print("Min-Max scaled:      ", [round(x, 3) for x in min_max(data)])
    print("Standardized (z):    ", [round(x, 3) for x in standardize(data)])
if __name__ == "__main__":
    main()
