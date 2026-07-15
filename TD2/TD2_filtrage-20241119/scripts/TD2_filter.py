# -*-coding:UTF8 -*
#-------------------------
# TD2 filtrage
# @author: cteuliere
#-------------------------

import numpy as np
import cv2
from matplotlib import pyplot as plt
import sys
import random

###############################################################
# Add Salt and pepper noise. p : noise ratio (0<p<1)
###############################################################
def sp_noise(image, p=0.01):

    imgnoisy = np.zeros(image.shape,np.uint8)

    for i in range(image.shape[0]):
        for j in range(image.shape[1]):
            rdn = random.random()
            if rdn < p:
                imgnoisy[i][j] = 0
            elif rdn > 1 - p:
                imgnoisy[i][j] = 255
            else:
                imgnoisy[i][j] = image[i][j]

    return imgnoisy

###############################################################
# Add Gaussian noise, given mean and standard deviation sig
###############################################################
def gauss_noise(image, mean=0, sig=50):

    noise = np.random.normal(mean, sig, image.shape)

    imgnoisy = image + noise
    imgnoisy = np.clip(imgnoisy, 0, 255)

    return imgnoisy.astype(np.uint8)

###############################################################
# Fonction principale du script :
# Usage : python3 TD2_filter.py "nomimage"
###############################################################
def main():

    #------------------------
    # Chargement de l'image
    #------------------------

    if len(sys.argv) > 1:
        filename = "../images/"+sys.argv[1]+".png" # Récupère le nom du fichier s'il est donné en argument, 
    else:
        filename = "../images/bird.png" # Image par défaut

    img = cv2.imread(filename) # Lecture d'une image avec OpenCV
    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY ) # Conversion en niveaux de gris

    plt.subplot(431) 
    plt.imshow(img, 'gray',vmin=0, vmax=255)
    plt.title('Image initiale')

    #------------------------
    # Images Bruitées
    #------------------------

    img_noisy1_pulse = sp_noise(img)
    img_noisy_gaussian = gauss_noise(img)

    plt.subplot(432)
    plt.imshow(img_noisy1_pulse, 'gray',vmin=0, vmax=255)
    plt.title('Bruit Impulsionnel')

    plt.subplot(433)
    plt.imshow(img_noisy_gaussian, 'gray',vmin=0, vmax=255)
    plt.title('Bruit Gaussien')

    #----------------------
    # Filtrage Moyen 3*3 et 11*11
    #----------------------

    W3_3 = (1/(3*3)) * (np.ones((3,3)))
    W11_11 = (1/(11*11)) * np.ones((11,11))

    img_noisy_gaussian_W3_filter = cv2.filter2D(img_noisy_gaussian, cv2.CV_32F, W3_3)
    img_noisy_gaussian_W11_filter = cv2.filter2D(img_noisy_gaussian, cv2.CV_32F, W11_11)

    plt.subplot(434)
    plt.imshow(img_noisy_gaussian_W3_filter, 'gray', vmin=0, vmax=255)
    plt.title('Filtre Moyen 3*3')

    plt.subplot(435)
    plt.imshow(img_noisy_gaussian_W11_filter, 'gray', vmin=0, vmax=255)
    plt.title('Filtre Moyen 11*11')

    #----------------------
    # FIltrage Gaussien
    #----------------------

    kernel_size = 7
    sigma = 2
    WG1D = cv2.getGaussianKernel(kernel_size, sigma)
    WG2D = WG1D @ np.transpose(WG1D)

    img_noisy_gaussian_filtered = cv2.filter2D(img_noisy_gaussian, cv2.CV_32F, WG2D)

    plt.subplot(436)
    plt.imshow(img_noisy_gaussian_filtered, 'gray',vmin=0, vmax=255)
    plt.title('Filtrage Gaussien')

    #------------------------
    # Filtres de Sobel
    #------------------------

    Wx = np.array([[-1,0,1],[-2,0,2],[-1,0,1]])
    Wy = np.transpose(Wx)

    Gx = cv2.filter2D(img, -1, Wx) # -1 : Profondeur de sortie = Profondeur d'entrée
    Gy = cv2.filter2D(img, -1, Wy)

    plt.subplot(437)
    plt.imshow(Gx, 'gray',vmin=0, vmax=255)
    plt.title('Gx Sobel')

    plt.subplot(438)
    plt.imshow(Gy,'gray',vmin=0, vmax=255)
    plt.title('Gy Sobel')

    #------------------------
    # Calculs Résultants
    #------------------------

    G_norme = np.sqrt(Gx**2 + Gy**2).astype(np.float32)
    G_norme = cv2.normalize(G_norme, None, 0, 255, cv2.NORM_MINMAX)
    G_norme = np.uint8(G_norme)

    Orientation = np.arctan2(Gy,Gx)
    Orientation = np.degrees(Orientation)

    plt.subplot(439)
    plt.imshow(G_norme, 'gray',vmin=0, vmax=255)
    plt.title('Normes')

    plt.subplot(4, 3, 10)
    plt.imshow(Orientation, 'gray',vmin=0, vmax=255)
    plt.title('Orientations')

    #------------------------
    # Filtres Médians et Bilatéraux
    #------------------------

    d = 3 # Taille du Voisinage. PLus il est grand plus le filtre Médian réagit mal.
    sC = 10 # Écart-type Colorimétrique
    sS = 5000 # Écart-type Spatial

    WMed = cv2.medianBlur(img_noisy_gaussian, d)
    WBil = cv2.bilateralFilter(img_noisy_gaussian, d, sC, sS)

    plt.subplot(4, 3, 11)
    plt.imshow(WMed, 'gray',vmin=0, vmax=255)
    plt.title('Filtre Médian')

    plt.subplot(4, 3, 12)
    plt.imshow(WBil, 'gray',vmin=0, vmax=255)
    plt.title('Filtre Bilatéral')
    plt.show()

if __name__ == "__main__":
    main()
