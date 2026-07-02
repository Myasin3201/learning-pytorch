import matplotlib.pyplot as plt
import numpy as np

x = np.arange(0, 3*np.pi , 0.1)
# y = np.sin(x)

# plt.plot(x,np.sin(x))
# plt.plot(x,np.cos(x))
# plt.xlabel('X')
# plt.ylabel('Y')
# plt.title('sin , cos')
# plt.legend(['sin' , 'cos'])
# plt.show()


plt.subplot(1,2,1)
plt.plot(x,np.sin(x))
plt.subplot(1,2,2)
plt.plot(x,np.cos(x))
plt.show()