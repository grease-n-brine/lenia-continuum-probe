import numpy as np
import matplotlib.pyplot as plt

arr = np.zeros((5, 5))
arr[2, 2] = 1
plt.imshow(arr, cmap='gray')
plt.show()