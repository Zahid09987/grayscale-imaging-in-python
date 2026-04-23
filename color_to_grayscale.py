print("\033c")
import numpy as np
import matplotlib.pyplot as plt

GbrAsal = plt.imread("../zahid.jpg")
row, col, depth = GbrAsal.shape

GbrGrayscale = np.zeros((row, col), dtype=GbrAsal.dtype)

for y in range(0, row):
    for x in range(0, col):
        GbrGrayscale[y, x] = GbrAsal[y, x, 0] * 0.299 + GbrAsal[y, x, 1] * 0.587 + GbrAsal[y, x, 2] * 0.114

plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.imshow(GbrAsal)
plt.title("Before")

plt.subplot(1, 2, 2)
plt.imshow(GbrGrayscale, cmap='gray')
plt.title("After Grayscale")

plt.show()