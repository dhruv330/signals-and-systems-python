import numpy as np
import matplotlib.pyplot as plt

def unit_step(n):
    x = np.array([1 if i>=0 else 0 for i in n])
    plt.stem(n, x)
    plt.title("Unit Step")
    plt.xlabel("n")
    plt.ylabel("x[n]")
    plt.grid()
    plt.show()
    return x

def unit_impulse(n):
    x = np.array([1 if i==0 else 0 for i in n])
    plt.stem(n, x)
    plt.title("Unit Impulse")
    plt.xlabel("n")
    plt.ylabel("δ[n]")
    plt.grid()
    plt.show()
    return x

def ramp_signal(n):
    x = np.array([i if i>=0 else 0 for i in n])
    plt.stem(n, x)
    plt.title("Ramp Signal")
    plt.xlabel("n")
    plt.ylabel("r[n]")
    plt.grid()
    plt.show()
    return x
