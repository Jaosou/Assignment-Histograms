import cv2
import matplotlib.pyplot as plt
import numpy as np

# โหลดภาพ (สมมติเป็นรูป 10x10 pixel)
img = cv2.imread("image/pic1.jpg")
# img = cv2.imread("image/nature.jpg")

# แปลงเป็น grayscale
gray = cv2.resize(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY),(100,100))
equalized = cv2.equalizeHist(gray)

print("Gray shape:", gray[0][1])

# ขนาดของภาพ
rows, cols = gray.shape
print("Rows:", rows)
print("Cols:", cols)

# ทำ histogram
hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
history = 0
total = 0
range_hist = range(0,256)
graphs = np.zeros(256, dtype=int)

equa_grah = np.zeros(256, dtype=int)

for i in range(rows) :
    for j in range (cols):
        graphs[gray[i][j]] += 1
        
equa_grahp = []
pixel_sum = np.sum(graphs)
cdf = 0
count = 0

for i in graphs:    
    if count == 0:
        cdf = (int(i))/pixel_sum
        print(int(graphs[count-1]), int(i))
        count += 1
        equa_grahp.append(cdf)
    else : 
        count_j  = 0
        total_cdf = 0
        total_cdf = equa_grahp[count-1] + (int(i))/pixel_sum
        for j in range(count+1):
            total_cdf += (int(graphs[count_j]))/pixel_sum
            print(int(graphs[count_j]))
        equa_grahp.append(total_cdf)
        count_j += 1
        count += 1


print("ผลรวมค่าพิกเซลทั้งหมด =", pixel_sum)
print("ค่าเฉลี่ย =", pixel_sum / (rows * cols))

# แสดงผล
plt.figure(figsize=(16,4))

plt.subplot(1,4,1)
plt.imshow(gray, cmap="gray")
plt.title(f"Grayscale Image ({rows}x{cols})")
plt.axis("off")

plt.subplot(1,4,2)
plt.plot(hist, color="black")
plt.title("Histogram of Grayscale")
plt.xlabel("Pixel Intensity (0-255)")
plt.ylabel("Frequency")

plt.subplot(1,4,3)
plt.plot(graphs, color="blue")
plt.title("Cumulative Pixel Sum (Total)")
plt.xlabel("Pixel Index (0 ~ 9999)")
plt.ylabel("Sum Value")

plt.subplot(1,4,4)
plt.plot(equa_grahp, color="blue")
plt.title("Cumulative Pixel Sum (Total)")
plt.xlabel("Pixel Index (0 ~ 9999)")
plt.ylabel("Sum Value")
plt.show()
