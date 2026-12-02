# Réponses aux questions

1. Que retourne imread() si le fichier n'existe pas ?
imread() retourne None (pas d'erreur). Il faut vérifier `if image is None`.

2. Différence entre BGR et niveaux de gris ?
BGR : image couleur à 3 canaux (Bleu, Vert, Rouge), valeurs de 0 à 255.
Niveaux de gris : un seul canal, intensité de 0 (noir) à 255 (blanc).

3. Effet de GaussianBlur() ?
Applique un flou gaussien : chaque pixel devient une moyenne pondérée de ses voisins. L'image est lissée et le bruit réduit.

4. Quand la détection de visages peut-elle échouer ?
Visage de profil, incliné ou partiellement caché (masque, lunettes), éclairage faible, image floue ou de petite taille, visage trop éloigné.
