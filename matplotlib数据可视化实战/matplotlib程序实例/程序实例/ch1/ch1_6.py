# ch1_6.py
import numpy as np

x1 = np.random.randint(10, 20)
print("回传值是10(含)至20(不含)的单一随机数")
print(x1)
print("-"*70)
print("回传一维数组10个元素, 值是1(含)至5(不含)的随机数")
x2 = np.random.randint(1, 5, 10)
print(x2)
print("-"*70)
print("回传单3*5数组, 值是0(含)至10(不含)的随机数")
x3 = np.random.randint(10, size=(3, 5))     
print(x3)














 
