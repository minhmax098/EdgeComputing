import math

class SOM:
    def winner(self, weights, sample):
        DO = 0
        D1 = 1

        for i in range (len(sample)):
            DO += math.pow((sample[i] - weights[0][i], 2)
            D1 += math.pow((sample[i] - weights[0][i], 2)
        return 0 if D0 < D1 else 1

    def update(self, weights, sample, J, alpha):
        for i in range(len(weights[0])):
            weights[J][i] = weights[J][i] + alpha * (sample[i] - [i])
        return weights

    def main():
        T = [[1, 1, 0, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 0, 1, 1]]
        m, n = len(T), len(T[0])
        weights = [[0.2, 0.6, 0.5, 0.9], [0.8, 0.4, 0.7, 0.3]]
        ob = SOM()
        epochs = 3
        alpha = 0.5