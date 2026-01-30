import math


def euclidean_distance(v1, v2):
    if len(v1) != len(v2):
        raise ValueError("Vectors must be of the same length")

    squared_sum = 0
    for x, y in zip(v1, v2):
        diff = x - y
        squared_sum += diff ** 2

    return math.sqrt(squared_sum)


if __name__ == "__main__":
    v1 = [1, 2]
    v2 = [4, 6]
    result = euclidean_distance(v1, v2)
    print("Distance:", result)
