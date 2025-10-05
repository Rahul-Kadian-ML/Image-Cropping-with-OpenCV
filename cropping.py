import cv2
img=cv2.imread('download.jpeg')
if img is None:
    print("Image not found")
else:
    print(img)
    cv2.imshow("Original:",img)
    cropped=img[40:220,30:300]
    cv2.imshow("Cropped image:",cropped)
    cv2.imwrite("cropped image.jpeg",cropped)
    print("Original and cropped both images are saved by me")
    cv2.waitKey(0)
    cv2.destroyAllWindows()