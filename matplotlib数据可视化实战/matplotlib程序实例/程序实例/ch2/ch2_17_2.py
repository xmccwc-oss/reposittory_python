# ch2_17_2.py
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0.1, 100, 10000)    
y = [(1+1/x)**x for x in x]
plt.plot(x, y)
plt.title('Euler Number',fontsize=24,loc='left',color='b',
          fontweight='bold',fontstyle='italic')
plt.show()




