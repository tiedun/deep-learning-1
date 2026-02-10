import numpy as np
import matplotlib.pyplot as plt

def step_func(x):
    if x > 0:
        return 1
    return 0

def step_func_vec(x):
    y = x > 0
    return y.astype(dtype=np.int64)

if __name__ == "__main__":
    x = np.linspace(-1, 1, 100)
    y = step_func_vec(x)

    plt.plot(x, y)
    plt.title("step_function")
    plt.show()
