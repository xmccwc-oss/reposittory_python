import numpy as np

def ch1_1():
    row1=[1,2,3]
    arr1=np.array(row1,dtype=np.int8,ndmin=2)
    print(f"数组arr1维度={arr1.ndim}")
    print(f"数组arr1外形={arr1.shape}")
    print(f"数组arr1大小={arr1.size}")
    print(f"每个数组元素占空间大小={arr1.itemsize}")
    print(f"数组元素类型={arr1.dtype}")
    print(f"数组arr1值={arr1}")
    row2=[4,5,6]
    arr2=np.array([row1,row2],dtype=np.int64,ndmin=2)
    print("="*70)
    print(f"数组arr2维度={arr2.ndim}")
    print(f"数组arr2外形={arr2.shape}")
    print(f"数组arr2大小={arr2.size}")
    print(f"每个数组元素占空间大小={arr2.itemsize}")
    print(f"数组元素类型={arr2.dtype}")
    print(f"数组arr2值={arr2}")

def ch1_2():
    x=np.array([[1,2,3],[4,5,6],[7,8,9]])
    print("="*70)
    print(f"数组维度={x.ndim}")
    print(f"每个数组元素所占空间的大小={x.itemsize}")
    print(f"数组元素的类型={x.dtype}")
    print(f"数组形状={x.shape}")
    print(f"数组大小={x.size}")

def ch1_3():
    x=np.array([[1,2,3],[4,5,6],[7,8,9]])
    print("="*70)
    print(x[0][1])
    print(x[1][1])

    print(x[0,0])
    print(x[0,1])

def ch1_4():
    x1=np.zeros((2,3),dtype=np.int8)
    x2=np.zeros((3,4),dtype=np.int64)
    print("="*70)
    print(x1)

def ch1_5():
    x1=np.ones((2,3),dtype=np.int8)
    print("="*70)
    print(x1)

def ch1_6():
    """使用random.randint()函数建立随机数数组"""
    x1=np.random.randint(10,20,dtype=np.int8)
    print("="*70)
    print("回传值是10（含10）至20（不含20）的单一随机数")
    print("="*70)
    print("回传值是一维数组10个元素，值是1（含）至5（不含）的随机数")
    x2=np.random.randint(1,5,dtype=np.int8,size=10)
    print(x2)
    print("="*70)
    print("回传值是3*5的数组，值是0（含）至10（不含）的随机数")
    x3=np.random.randint(0,10,dtype=np.int8,size=(3,5))
    print(x3)

def ch1_7():
    x=np.arange(16)
    y=np.arange(1,16)
    z=np.arange(1,16,2)

    print("="*70)
    print(f"x={x},y={y},z={z}")

def ch1_8():
    x=np.arange(0,2,0.1)
    print("="*70)
    print(f"x={x}")

def ch1_9():
    x=np.linspace(0,2,100)
    print("="*70)
    print(f"x={x}")

def ch1_10():
    x=np.arange(16)
    print("="*70)
    print(np.reshape(x,(2,8)))

def ch1_11():
    x=np.arange(16)
    print("="*70)
    print(x)
    print(np.reshape(x,(4,-1)))

def ch1_12():
    x=np.arange(16)
    print("="*70)
    print(x)
    print(np.reshape(x,(-1,8)))


# ch1_1()
# ch1_2()
# ch1_3()
# ch1_4()
# ch1_5()
# ch1_6()
# ch1_7()
# ch1_8()
ch1_9()
ch1_10()
ch1_11()
ch1_12()



