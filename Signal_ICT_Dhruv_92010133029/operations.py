import numpy as np
import matplotlib.pyplot as plt

def time_shift(sig,k):
    y = np.roll(sig,k)
    plt.plot(sig,label="Original")
    plt.plot(y,label="Shifted")
    plt.title("Time Shift")
    plt.legend()
    plt.grid()
    plt.show()
    return y

def time_scale(sig,k):
    n = np.arange(0,len(sig))
    n2 = n*k
    plt.stem(n2,sig)
    plt.title("Time Scaling")
    plt.grid()
    plt.show()
    return n2,sig

def signal_addition(s1,s2):
    m = min(len(s1),len(s2))
    y = s1[:m] + s2[:m]
    plt.plot(s1[:m],label="s1")
    plt.plot(s2[:m],label="s2")
    plt.plot(y,label="s1+s2")
    plt.title("Signal Addition")
    plt.legend()
    plt.grid()
    plt.show()
    return y

def signal_multiplication(s1,s2):
    m = min(len(s1),len(s2))
    y = s1[:m] * s2[:m]
    plt.plot(s1[:m],label="s1")
    plt.plot(s2[:m],label="s2")
    plt.plot(y,label="s1*s2")
    plt.title("Signal Multiplication")
    plt.legend()
    plt.grid()
    plt.show()
    return y
