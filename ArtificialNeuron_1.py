# import required module
import numpy as np
# define the neuron with y=..

class ArtificialNeuron:
    def __init__(self, n_inputs, activation='logistic'):
        self.weights = np.random.randn(n_inputs)
        self.bias = np.random.randn()
        self.activation = activation
    
    def __call__(self, x):
        z = np.dot(x, self.weights) + self.bias
        if self.activation == 'logistic':
            return 1 / (1 + np.exp(-z))
        elif self.activation == 'relu':
            return np.maximum(0, z)
        else:    #linear
            return z
        
# example
neuron = ArtificialNeuron(n_inputs=5)
x = np.array([0.3, -1.2, 0.7, 5.7, 7.8])
y = neuron(x)
print(f'Input: {x}')
print(f'Output: {y}')
print(f'Weight: {neuron.weights}')
print(f'Bias: {neuron.bias}')
