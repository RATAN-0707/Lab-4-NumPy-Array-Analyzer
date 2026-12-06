import numpy as np

n = int(input())
arr = np.array(list(map(int, input().split())))

print("Maximum:", arr.max())
print("Minimum:", arr.min())
print("Mean:", arr.mean())
print("Elements at indices 1, 3, 5, ...:", arr[1::2])
print("After adding 5:", arr + 5)
print(f"Mean (2 dp): {arr.mean():.2f}")


