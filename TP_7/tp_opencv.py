import cv2

image = cv2.imread('images (1).jpg')
if image is None:
    print("Fichier introuvable")
    exit()

gris = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
flou = cv2.GaussianBlur(gris, (5, 5), 0)

cv2.imwrite('resultat.jpg', flou)
print("Image enregistrée")
pip install opencv-python
pip install opencv-python
py -3.12 -m pip install opencv-python
exit
py -3.12 -m pip install opencv-python
Successfully installed ...

