import cv2

image = cv2.imread("image.jpg")

if image is None:
    print("Erreur : image.jpg introuvable")
else:
    hauteur, largeur = image.shape[:2]
    redimensionnee = cv2.resize(image, (largeur // 2, hauteur // 2))
    cv2.imwrite("image_redimensionnee.jpg", redimensionnee)

    cv2.imshow("Originale", image)
    cv2.imshow("Redimensionnee", redimensionnee)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    