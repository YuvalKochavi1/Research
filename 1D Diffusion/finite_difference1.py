import numpy as np
import matplotlib.pyplot as plt

dt = 0.5  # time step
t = np.linspace(-2,4,60) # time array
f=np.sin(t)

dfdt = np.cos(t)  # analytical derivative

#plotting
plt.figure()
plt.plot(t,f,label='f(t) = sin(t)')
plt.plot(t,dfdt,label="df/dt = cos(t)")
plt.xlabel('Time (s)')
plt.ylabel('Function values')
plt.title('Function and its Derivative')
plt.legend(['Function', 'exact Derivative'])
plt.show()

#forward difference
dfdtF = (np.sin(t+dt) - np.sin(t)) / dt #error is O(dt)
#backward difference
dfdtB = (np.sin(t) - np.sin(t-dt)) / dt #error is O(dt)
#central difference
dfdtC = (np.sin(t+dt) - np.sin(t-dt)) / (2*dt) #error is O(dt^2)

#plotting
plt.figure()
plt.subplot(1,2,1)
plt.plot(t,dfdt,label="df/dt = cos(t)")
plt.plot(t,dfdtF,label="Forward Difference")
plt.plot(t,dfdtB,label="Backward Difference")
plt.plot(t,dfdtC,label="Central Difference")
plt.legend(['exact Derivative', 'Forward Difference', 'Backward Difference', 'Central Difference'])
plt.grid(True)
plt.xlabel('Time (s)')
plt.ylabel('Derivative values')
#zoomed in view
plt.subplot(1,2,2)
plt.plot(t,dfdt,label="df/dt = cos(t)")
plt.plot(t,dfdtF,label="Forward Difference")
plt.plot(t,dfdtB,label="Backward Difference")
plt.plot(t,dfdtC,label="Central Difference")
plt.xlim(1,3)
plt.show()


