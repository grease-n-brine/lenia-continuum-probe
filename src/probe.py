import numpy as np
import matplotlib.pyplot as plt

class Probe:
    def __init__(self, size=5):
        self.arr = np.zeros((size, size))

    def show(self):
        plt.imshow(self.arr, cmap='gray')
        plt.show()

    def wrap(self, x, y):
        size = self.arr.shape[0]
        
        return x % size, y % size