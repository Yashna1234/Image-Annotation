import cv2
import matplotlib.pyplot as plt
image_path="Unknown.jpeg"
image=cv2.imread(image_path)
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

height, width=image_rgb.shape[:2]

rect1_height=50
rect1_width=100
rect1_top_left=(50,50)
rect1_bottom_right=(rect1_top_left[0]+rect1_width,rect1_top_left[1]+rect1_height)
cv2.rectangle(image_rgb,rect1_top_left, rect1_bottom_right, (255,0,0),2)
rect2_height=35
rect2_width=80
rect2_top_left=(20,20)
rect2_bottom_right=(rect2_top_left[0]+rect2_width,rect2_top_left[1]+rect2_height)
cv2.rectangle(image_rgb,rect2_top_left, rect2_bottom_right, (255,0,0),2)

center=(width // 2,height // 2)
radius=40
cv2.circle(image_rgb,center,radius,(0,0,255),2)

font=cv2.FONT_HERSHEY_COMPLEX
font_scale=0.7
thickness=2
cv2.putText
cv2.putText(image_rgb,'Top-Left-Triangle', (rect1_top_left[0], rect1_top_left[1] - 10), font, font_scale, (255,0,0), thickness, cv2.LINE_AA)

plt.figure(figsize=(12,8))
plt.imshow(image_rgb)
plt.axis('off')
plt.title("Image annotation")
plt.show()