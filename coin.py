import cv2 #導入OpenCV函式庫
import numpy as np #導入numpy函式庫

img = cv2.imread("coin_img.jpg") #讀取圖片
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) #將彩色圖片轉為灰階圖像
blur = cv2.GaussianBlur(gray, (15, 15), 0) #將灰階圖像進行高斯模糊，減少雜訊干擾
edges = cv2.Canny(blur, 50, 150) #邊緣偵測
contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE) #從邊緣圖中偵測輪廓

coin_count = 0
coin_1 = 0
coin_5 = 0
coin_10 = 0
coin_50 = 0
for c in contours:
    if cv2.contourArea(c) > 49.5:
        (x, y), radius = cv2.minEnclosingCircle(c)
        center = (int(x), int(y))
        radius = int(radius)
        coin_count += 1
        if radius <= 65:
            coin_1 += 1
            cv2.circle(img, center, radius, (0, 0, 255), 5)
            cv2.putText(img, f'{coin_1}', center, cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 5)
        if 65 < radius <= 70:
            coin_5 += 1
            cv2.circle(img, center, radius, (0, 255, 255), 5)
            cv2.putText(img, f'{coin_5}', center, cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 255), 5)
        if 70 < radius <= 85:
            coin_10 += 1
            cv2.circle(img, center, radius, (0, 255, 0), 5)
            cv2.putText(img, f'{coin_10}', center, cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 5)
        if 85 < radius:
            coin_50 += 1
            cv2.circle(img, center, radius, (255, 0, 0), 5)
            cv2.putText(img, f'{coin_50}', center, cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 0, 0), 5)
cv2.putText(img, f'total coins: {coin_count}', (30, 60), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 0), 3)
cv2.putText(img, f'1: {coin_1}', (30, 120), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 3)
cv2.putText(img, f'5 {coin_5}', (30, 180), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 255), 3)
cv2.putText(img, f'10: {coin_10}', (30, 240), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 3)
cv2.putText(img, f'50: {coin_50}', (30, 300), cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 0, 0), 3)

cv2.namedWindow("coin", cv2.WINDOW_NORMAL)
cv2.imshow("coin", img)
cv2.waitKey(0)
cv2.destoryAllWindows()
