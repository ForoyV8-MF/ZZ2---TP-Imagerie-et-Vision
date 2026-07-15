# -*-coding:UTF8 -*
#-------------------------------
# script du TD1
# Utilisation de ginput()
#-------------------------------

import cv2
import numpy as np
from matplotlib import pyplot as plt

M = 256

# Récupère les canaux H et V d'une image
def get_HV_canals(filename):

    # Chargement de l'Image
    img = cv2.imread(filename)

    # Récupération des canaux H et V de HSV
    img_HSV = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)
    canal_H = img_HSV[:, :, 0]
    canal_V = img_HSV[:, :, 2]

    return img, img_HSV, canal_H, canal_V

# Interroge le pixel voulu et renvoit sa teinte
def select_get_Pixel_Informations(img):

    # Interrogation du pixel à l'utilisateur et affichage de l'image pour i > 0
    plt.subplot(111)
    plt.imshow(img, cmap = "gray", vmin = 0, vmax = M-1)
    pix_p = plt.ginput() # Position du pixel demandé, p pour position
    print("Pixel Interrogé : ", pix_p[0]) # (y, x) ...

    # Récupération de la position du pixel sur l'image (pix_p est une matrice 1*1 de 1 doublet)
    x, y = pix_p[0]
    y_int, x_int = int(round(x)), int(round(y)) # Attention ! ginput() renvoie (y, x) ...
    print("Arrondissement de la position : ", x_int, y_int)

    # Récupération du triplet RGB du pixel
    pix_RGB = img[x_int, y_int]
    print("RGB : ", pix_RGB) # Là c'est une couleur RGB

    # Récupération de la teinte de référence du pixel cliqué via une image de taille 1*1 temporaire
    img_temp = np.uint8([[[pix_RGB[0], pix_RGB[1], pix_RGB[2]]]]) # (Via une image de taille 1*1 temporaire)
    img_temp = cv2.cvtColor(img_temp, cv2.COLOR_RGB2HSV)
    pix_H = img_temp[:, :, 0][0][0]
    print("HSV : ", pix_H, "\n") # Plus facile à utiliser

    return pix_H

# Choisit les pixels concernés par une intervalle de teinte et renvoit ses masques
def concerned_pixels(pix_H, canal_H, ep):

    # Création du masque des pixels concernés
    mask_h = (canal_H > pix_H - ep) & (canal_H < pix_H + ep) # élit les pixels compris dans teinte +- tolérance
    mask_h_inverted = (1 - mask_h) # Pour multiplier par 0 les pixels concernés

    return mask_h, mask_h_inverted

# Transforme une image HSV en RGB
def HSV_to_RGB(img_HSV):

    # On repasse en RGB
    img = cv2.cvtColor(img_HSV, cv2.COLOR_HSV2RGB)

    return img

# Change toute couleur indiquée en noir
def reset_Value(tolerance):

    # Chargement de l'Image et des canaux
    filename = '../images/soir.png'
    img, img_HSV, canal_H, canal_V = get_HV_canals(filename)

    # Interrogation et récupération des informations du pixel choisi
    pix_H = select_get_Pixel_Informations(img)

    # Tolérance
    ep = tolerance

    # Récupération du masque des pixels concernés
    mask_h, mask_h_inverted = concerned_pixels(pix_H, canal_H, ep)

    # Transformation du canal V, la mise à 0 de V crée du noir
    canal_V = canal_V * mask_h_inverted

    # Application du nouveau canal V
    img_HSV[:, :, 2] = canal_V

    # Récupération de l'image en RGB
    img = HSV_to_RGB(img_HSV)

    plt.imshow(img, cmap = "gray", vmin = 0, vmax = M-1)
    plt.show()

def change_Color(tolerance, teinte):

    # Chargement de l'Image et des canaux
    filename = '../images/billard_large.jpg'
    img, img_HSV, canal_H, canal_V = get_HV_canals(filename)

    # Interrogation et récupération des informations du pixel choisi
    pix_H = select_get_Pixel_Informations(img)

    # Tolérance et choix de la nouvelle teinte
    ep = tolerance
    H_New = teinte

    # Récupération du masque des pixels concernés
    mask_h, mask_h_inverted = concerned_pixels(pix_H, canal_H, ep)

    # Transformation du canal H, la mise à 0 des pixels concernés
    canal_H = canal_H * mask_h_inverted + mask_h * H_New # Mise à 0 des pixels concernés et ajout de la teinte

    # Application du nouveau canal H
    img_HSV[:, :, 0] = canal_H

    # Récupération de l'image en RGB
    img = HSV_to_RGB(img_HSV)

    plt.imshow(img, cmap = "gray", vmin = 0, vmax = M-1)
    plt.show()

def main():

    reset_Value(17)
    change_Color(15, 130)

if __name__ == '__main__':
    main()
