import numpy as np
import matplotlib.pyplot as plt

def step_function(x):
    return np.array(x > 0, dtype = np.int64)

if __name__ == "__main__":
    x = np.linspace(-5, 5, 100)
    y = step_function(x)

    plt.plot(x, y)
    plt.ylim(-0.1, 1.1)

    plt.show()
