from collections import Counter, defaultdict
DATA = [
    ({"fever":"yes","cough":"yes","sneeze":"no"}, "class_A"),
    ({"fever":"yes","cough":"yes","sneeze":"yes"}, "class_A"),
    ({"fever":"no","cough":"no","sneeze":"yes"}, "class_B"),
    ({"fever":"no","cough":"no","sneeze":"yes"}, "class_B"),
    ({"fever":"no","cough":"yes","sneeze":"no"}, "class_B"),
]

def train(data):
    classes = Counter(label for _, label in data)
    feature_counts = defaultdict(Counter)
    for features, label in data:
        for name, value in features.items():
            feature_counts[(label, name)][value] += 1
    return classes, feature_counts

def predict(sample, model):
    classes, counts = model
    scores = {}
    for label, total in classes.items():
        score = total / sum(classes.values())
        for name, value in sample.items():
            score *= (counts[(label, name)][value] + 1) / (total + 2)
        scores[label] = score
    return max(scores, key=scores.get), scores

if __name__ == "__main__":
    print("BayesCare learning demo (synthetic labels only; not diagnosis).")
    sample = {k: input(f"{k} (yes/no): ").strip().lower() for k in ("fever","cough","sneeze")}
    label, scores = predict(sample, train(DATA))
    print("Predicted demo category:", label)
    print("Scores:", scores)
    print("For health concerns, ask a qualified healthcare professional.")
