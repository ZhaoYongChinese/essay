import torch

# 从列表创建
data = [[1, 2], [3, 4]]
tensor = torch.tensor(data, dtype=torch.float32)
print(tensor)

# 均匀分布矩阵
uniform = torch.rand(3, 3)  # 0-1均匀分布

# 正态分布矩阵
normal = torch.randn(3, 3)  # 均值0方差1

# 整数随机矩阵
integers = torch.randint(0, 10, (3, 3))  # [0,10)区间

# 单位矩阵
identity = torch.eye(4)

# 等差数列
linspace = torch.linspace(0, 10, 5)  # 0到10的5等分
print("Uniform:\n", uniform)
print("Normal:\n", normal)
print("Integers:\n", integers)
print("Identity:\n", identity)
print("Linspace:\n", linspace)

import numpy as np

np_array = np.array([[1, 2], [3, 4]])
tensor_from_np = torch.from_numpy(np_array)

# 反向转换
new_np = tensor_from_np.numpy()
print("Tensor from NumPy:\n", tensor_from_np)
print("Back to NumPy:\n", new_np)