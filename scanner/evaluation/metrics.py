def safe_divide(numerator, denominator):
    if denominator == 0:
        return None

    return numerator / denominator


def calculate_metrics(y_true, y_pred):
    if len(y_true) != len(y_pred):
        raise ValueError("Label and prediction counts must match")

    if not y_true:
        raise ValueError("Evaluation dataset must not be empty")

    for label in y_true + y_pred:
        if type(label) is not int or label not in (0, 1):
            raise ValueError("Labels must be 0 or 1")

    tp = 0
    tn = 0
    fp = 0
    fn = 0

    for actual, predicted in zip(y_true, y_pred):
        if actual == 1 and predicted == 1:
            tp += 1
        elif actual == 0 and predicted == 0:
            tn += 1
        elif actual == 0 and predicted == 1:
            fp += 1
        elif actual == 1 and predicted == 0:
            fn += 1

    accuracy = safe_divide(tp + tn, tp + tn + fp + fn)
    precision = safe_divide(tp, tp + fp)
    recall = safe_divide(tp, tp + fn)
    f1_score = safe_divide(2 * tp, 2 * tp + fp + fn)
    specificity = safe_divide(tn, tn + fp)

    return {
        "total": len(y_true),
        "tp": tp,
        "tn": tn,
        "fp": fp,
        "fn": fn,
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1_score": f1_score,
        "specificity": specificity,
    }