def evaluate(results, ground_truth):
    correct = 0

    for r, g in zip(results, ground_truth):
        if g in r:
            correct += 1

    accuracy = correct / len(results)
    return accuracy