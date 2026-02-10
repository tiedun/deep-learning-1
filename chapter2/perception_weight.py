import numpy as np

def AND(x1, x2):
    x = np.array([x1, x2])
    w = np.array([0.5, 0.5])
    b = -0.7

    if np.sum(x*w) + b > 0:
        return 1

    return 0

def OR(x1, x2):
    x = np.array([x1, x2])
    w = np.array([0.5, 0.5])

    b = -0.3

    if np.sum(x * w) + b > 0:
        return 1

    return 0

def NAND1(x1, x2):
    x = np.array([x1, x2])
    w = np.array([0.5, 0.5])
    b = -0.7

    if np.sum(x * w) + b > 0:
        return 0

    return 1

def NAND2(x1, x2):
    x = np.array([x1, x2])
    w = np.array([-0.5, -0.5])
    b = 0.7

    if np.sum(x * w) + b > 0:
        return 1

    return 0

def XOR(x1, x2):
    y1 = NAND1(x1, x2)
    y2 = OR(x1, x2)
    y = AND(y1, y2)

    return y

if __name__ == "__main__":
    print(f"{AND(1, 1) = }")
    print(f"{AND(1, 0) = }")
    print(f"{AND(0, 1) = }")
    print(f"{AND(0, 0) = }")

    print(f"{OR(1, 1) = }")
    print(f"{OR(1, 0) = }")
    print(f"{OR(0, 1) = }")
    print(f"{OR(0, 0) = }")

    print(f"{NAND1(1, 1) = }")
    print(f"{NAND1(1, 0) = }")
    print(f"{NAND1(0, 1) = }")
    print(f"{NAND1(0, 0) = }")

    print(f"{NAND2(1, 1) = }")
    print(f"{NAND2(1, 0) = }")
    print(f"{NAND2(0, 1) = }")
    print(f"{NAND2(0, 0) = }")

    print(f"{XOR(1, 1) = }")
    print(f"{XOR(1, 0) = }")
    print(f"{XOR(0, 1) = }")
    print(f"{XOR(0, 0) = }")