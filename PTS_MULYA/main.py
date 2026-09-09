from pydoc import text

import cv2 as cv
import pandas as pd

img = cv.imread("Black.jpg")
image = cv.resize(img, (1000, 1000))

text1 = ("\"Janganlah kamu membuat seolah-\"")
text2 = ("olah kamu mau memerintah atas")
text3 = ("mereka yang dipercayakan")
text4 = ("kepadamu,tetapi hendaklah ")
text5 =("kamu")
text6 = ("menjadi TELADAN")
text7 = ("bagi")
text8 = ("kawanan domba itu.\"")
text9 = ("1 Petrus 5:3")
text10 = ("@ayatalkitabharian")
font = cv.FONT_HERSHEY_DUPLEX 
font_scale = 1 
tickness = 1
textColor = (255, 255, 255)  

cv.putText(image, text1, (300, 350), font, font_scale, textColor, tickness, cv.LINE_AA)
cv.putText(image, text2, (305, 380), font, font_scale, textColor, tickness, cv.LINE_AA)
cv.putText(image, text3, (335, 410), font, font_scale, textColor, tickness, cv.LINE_AA)
cv.putText(image, text4, (295, 440), font, font_scale, textColor, tickness, cv.LINE_AA)
cv.putText(image, text5, (680, 440), font, font_scale, (0,215,255), tickness, cv.LINE_AA)
cv.putText(image, text6, (345, 470), font, font_scale,(0,215,255) , tickness, cv.LINE_AA)
cv.putText(image, text7, (600,470), font, font_scale, textColor, tickness, cv.LINE_AA)
cv.putText(image, text8, (360, 500), font, font_scale, textColor, tickness, cv.LINE_AA)
cv.putText(image, text9, (410, 600), font, font_scale, textColor, tickness, cv.LINE_AA)
cv.putText(image, text10, (430, 730), font, 0.5, textColor, tickness, cv.LINE_AA)

cv.imshow('Image', image)
cv.waitKey(0)
cv.destroyAllWindows()