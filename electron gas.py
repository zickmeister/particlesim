import numpy as np

particles = int(input("enter number of particles: "))
step = float(input("enter time step: "))
time = float(input("enter total simulation time: "))

x = 2*np.random.rand(particles, 2)
f = np.zeros(particles, 2)

def f_compute(particles, x):
    for i in range(particles - 1):
        

