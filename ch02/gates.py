import numpy as np

def perceptron(x, w, b):
    total = np.sum(x*w)+b
    if total > 0:
        return 1
    else:
        return 0
def AND(x1, x2):
    x = np.array([x1, x2])   # 把两个输入打包成一组
    w = np.array([0.5, 0.5]) # 书上与门的权重
    b = -0.8                # 书上与门的偏置是多少？
    return  perceptron(x, w, b)               # 调用上面的 perceptron，把 x、w、b 交给它
print(AND(0, 0), AND(1, 0), AND(0, 1), AND(1, 1))

def NAND(x1, x2):
    # 与非门：和与门正好相反。w 和 b 都取与门的相反数
    x = np.array([x1, x2])
    w = np.array([-0.5, -0.5])
    b = 0.8
    return perceptron(x, w, b)

def OR(x1, x2):
    # 或门：w 和与门一样，b 用你第一次运行时那个值
    x = np.array([x1, x2])
    w = np.array([0.5, 0.5])
    b = -0.3
    return perceptron(x, w, b)

def XOR(x1, x2):
    s1 = NAND(x1, x2)
    s2 = OR(x1, x2)
    return AND(s1, s2)   # 把 s1 和 s2 交给与门？
for gate in [AND, NAND, OR, XOR]:
    print(gate.__name__, gate(0, 0), gate(1, 0), gate(0, 1), gate(1, 1))