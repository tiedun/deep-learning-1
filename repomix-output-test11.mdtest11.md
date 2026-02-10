This file is a merged representation of a subset of the codebase, containing specifically included files, combined into a single document by Repomix.

# File Summary

## Purpose
This file contains a packed representation of a subset of the repository's contents that is considered the most important context.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Repository files (if enabled)
5. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.

## Notes
- Some files may have been excluded based on .gitignore rules and Repomix's configuration
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files
- Only files matching these patterns are included: chapter1, chapter2, chapter3
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
```
chapter1/__init__.py
chapter1/hungry.py
chapter1/lena.png
chapter1/man.py
chapter1/mat_test.py
chapter2/__init__.py
chapter2/perception_weight.py
chapter2/perceptron.py
chapter3/__init__.py
chapter3/step_func.py
chapter3/step_func01.py
chapter3/test.ipynb
```

# Files

## File: chapter1/__init__.py
```python

```

## File: chapter1/hungry.py
```python
print("I'm hungry!")
```

## File: chapter1/man.py
```python
class Man:
    def __init__(self, name):
        self.name = name
        print("Initialised!")

    def hello(self):
        print(f"Hello~ {self.name}")

    def goodby(self):
        print(f"Goodby~ {self.name}")

if __name__ == "__main__":
    tom = Man("Tom")
    tom.hello()
    tom.goodby()
```

## File: chapter1/mat_test.py
```python
import matplotlib.pyplot as plt
from matplotlib.image import imread

img = imread('lena.png')
plt.imshow(img)
plt.show()
```

## File: chapter2/__init__.py
```python

```

## File: chapter2/perception_weight.py
```python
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
```

## File: chapter2/perceptron.py
```python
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
```

## File: chapter3/__init__.py
```python

```

## File: chapter3/step_func.py
```python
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
```

## File: chapter3/step_func01.py
```python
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
```

## File: chapter3/test.ipynb
```
{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "ba133b34",
   "metadata": {},
   "outputs": [],
   "source": [
    "import numpy as np"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "fdb27cf6",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[1 2 4]\n"
     ]
    }
   ],
   "source": [
    "a = np.array([1, 2, 4])\n",
    "b = a > 2\n",
    "print(a)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "3b1a4560",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "array([False, False,  True])"
      ]
     },
     "execution_count": 3,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "b"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "24bcbb04",
   "metadata": {},
   "outputs": [],
   "source": [
    "b=b.astype(int)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "e27b565c",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "array([0, 0, 1])"
      ]
     },
     "execution_count": 5,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "b"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "35d7697d",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "new_torch",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.12.12"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
```
