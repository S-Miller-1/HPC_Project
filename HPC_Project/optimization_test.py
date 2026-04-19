import time
import random
import numpy as np

size = 5_000_000

# ---------------------------
# 1. Random Access (Worst)
# ---------------------------
data = list(range(size))
random.shuffle(data)

start = time.time()
total = 0
for i in range(len(data)):
    total += data[i]
end = time.time()

print("Random Access Time:", end - start)


# ---------------------------
# 2. Sequential Access
# ---------------------------
data = list(range(size))

start = time.time()
total = sum(data)
end = time.time()

print("Sequential Access Time:", end - start)


# ---------------------------
# 3. NumPy Optimized
# ---------------------------
data = np.arange(size)

start = time.time()
total = np.sum(data)
end = time.time()

print("NumPy Time:", end - start)