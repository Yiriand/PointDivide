import matplotlib.pyplot as plt
import numpy as np
import random

def points_and_line():
    N=100
    p = np.random.random([N,2]) * 20 - 10

    print("Macierz losowych elementów p:")
    print(p)

    X = np.arange(-10,10,0.2)
    Y = X
    plt.plot(X,Y)

    for i in range(100):
        if p[i,0] < p[i,1]:
            plt.plot(p[i,0], p[i,1],'.',color='gray')
        else:
            plt.plot(p[i,0], p[i,1],'.',color='black')

    plt.show()

def points_and_sin():
    N=100
    p = np.random.random([N,2]) * 10 - 5
    d = np.zeros(100)

    print("Macierz losowych elementów p2:")
    print(p)

    X = np.arange(-5,5,0.1)
    Y = 2*np.sin(X) - (X/2)
    plt.plot(X,Y)

    for i in range(100):
        if (2*np.sin(p[i,0]) - (p[i,0]/2)) < p[i,1]:
            d[i] = 1
    
    for i in range(100):
        if d[i]:
            plt.plot(p[i,0], p[i,1],'.',color='gray')
        else:
            plt.plot(p[i,0], p[i,1],'.',color='black')
    
    plt.show()

points_and_line()
points_and_sin()