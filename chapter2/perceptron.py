def AND(x, y):
    theta, a, b = 0.7, 0.5, 0.5

    if (a*x + b*y >theta):
        return 1
    return 0

def OR(x, y):
    theta, a, b = 0.3, 0.5, 0.5

    if (a*x + b*y > theta):
        return 1
    return 0

def NAND(x, y):
    theta, a, b = -0.7, -0.5, -0.5

    if (a*x + b*y < theta):
        return 0
    return 1

def NAND1(x, y):
    theta, a, b = 0.7, 0.5, 0.5

    if (a*x + b*y > theta):
        return 0
    return 1


if __name__ == "__main__":
    print(f"{AND(1,1) = }")
    print(f"{AND(1,0) = }")
    print(f"{AND(0,1) = }")
    print(f"{AND(0,0) = }")

    print(f"{OR(1,1) = }")
    print(f"{OR(1,0) = }")
    print(f"{OR(0,1) = }")
    print(f"{OR(0,0) = }")

    print(f"{NAND(1,1) = }")
    print(f"{NAND(1,0) = }")
    print(f"{NAND(0,1) = }")
    print(f"{NAND(0,0) = }")

    print(f"{NAND1(1,1) = }")
    print(f"{NAND1(1,0) = }")
    print(f"{NAND1(0,1) = }")
    print(f"{NAND1(0,0) = }")
