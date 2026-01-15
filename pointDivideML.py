import numpy as np
import matplotlib.pyplot as plt

def Example_task():
    x = np.array([[0,0],
                [0,1],
                [1,0],
                [1,1]])
    d = np.array([0,
                0,
                0,
                1])
    
    w = np.random.random(3)
    mi = 0.1
    repeats = 10

    print(w)
    xx = np.arange(-1,3)
    yy = -(w[1]/w[2])*xx + (w[0]/w[2])
    plt.plot(xx,yy, 'b--')

    for j in range(repeats):
        for i in range(len(x)):
            xx = x[i]
            dd = d[i]
        
            s = xx[0]*w[1] + xx[1]*w[2] + -1*w[0]
            if s >= 0:
                y = 1
            else:
                y = 0
            
            w[0] = w[0] + mi*(dd-y)*(-1)
            w[1] = w[1] + mi*(dd-y)*(xx[0])
            w[2] = w[2] + mi*(dd-y)*(xx[1])
            
            if j == (repeats - 1):
                print("x1: ", xx[0], "x2: ", xx[1], "d: ", dd, "y: ", y)
    #Show line
    xx = np.arange(-1,3)
    yy = -(w[1]/w[2])*xx + (w[0]/w[2])
    plt.plot(xx,yy, 'r-')

    for i in range(len(x)):
        if d[i] == 0:
            plt.plot(x[i,0],x[i,1], 'ko')
        else:
            plt.plot(x[i,0],x[i,1], 'm*')

    plt.show()
    print(w)
    print("Number of loops used: ", repeats)

def Random_points_task():
    N = 20
    x1 = 4*np.random.random((N, 2))
    x2 = 5 + 4*np.random.random((N, 2))
    x = np.append(x1, x2, axis = 0)
    
    d = np.append(np.zeros(N), np.ones(N))

    for i in range(len(x)):
        if d[i] == 0:
            plt.plot(x[i,0],x[i,1], 'm.')
        else:
            plt.plot(x[i,0],x[i,1], 'b.')

    w = 4 * np.random.random(3) + (-4) * np.random.random(3)

    mi = 0.1
    repeats = 0
    repeat = True
    y = np.zeros(2*N)

    print("Wagi przed nauczeniem ",w)
    xx = np.arange(0,10)
    yy = -(w[1]/w[2])*xx + (w[0]/w[2])
    plt.plot(xx,yy, 'b--')



    while repeat:
        repeat = False
        repeats += 1
        for i in range(len(x)):
            xx = x[i]
            dd = d[i]
        
            s = xx[0]*w[1] + xx[1]*w[2] + -1*w[0]
            if s >= 0:
                y[i] = 1
            else:
                y[i] = 0
            
            w[0] = w[0] + mi*(dd-y[i])*(-1)
            w[1] = w[1] + mi*(dd-y[i])*(xx[0])
            w[2] = w[2] + mi*(dd-y[i])*(xx[1])

            if (dd-y[i]) != 0:
                repeat = True
        if repeat == False:
            for i in range(len(x)):
                print("x: ", x[i], "d: ", d[i], "y: ", y[i])
            print("Number of repeats is ", repeats)
            break
    
    print("Wagi po nauczeniu ", w)
    xx = np.arange(0,10)
    yy = -(w[1]/w[2])*xx + (w[0]/w[2])
    plt.plot(xx,yy, 'r-')
    plt.ylim(-5,10)
    
    count = input("Ile punktów chcesz podać: ")
    for i in range(int(count)):
        u = input("coordinates(x,y): ").split()
        u = [float(i) for i in u]
        
        s = u[0]*w[1] + u[1]*w[2] + -1*w[0]
        
        if s < 0:
            plt.plot(u[0],u[1], 'm*')
        else:
            plt.plot(u[0],u[1], 'b*')
    
    plt.show()

Example_task()
Random_points_task()