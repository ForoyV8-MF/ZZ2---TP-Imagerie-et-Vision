# -*-coding:UTF8 -*
#-------------------------
# TD2 filtrage
#@author: cteuliere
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
        filename = "../images/"+sys.argv[1]+".png" #Récupère le nom du fichier s'il est donné en argument, 
    else:
        filename = "../images/bird.png" #Image par défaut

    img = cv2.imread(filename) #Lecture d'une image avec OpenCV
    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY ) #Conversion en niveaux de gris


    #------------------------
    # Images Bruit
    #------------------------

    img_noisy1 = sp_noise(img)
    img_noisy2 = gauss_noise(img)

    #----------------------
    # Gaussien
    #----------------------

    kernel_size = 7
    sigma = 2
    WG1D = cv2.getGaussianKernel(kernel_size,sigma)
    WG2D = WG1D @ np.transpose(WG1D)

    W3_3 = (1/9)*(np.ones((3,3)))
    W11_11 = (1/(11*11))*np.ones((11,11))

    Wx = np.array([[-1,0,1],[-2,0,2],[-1,0,1]])
    Wy = np.transpose(Wx)

    WMed = cv2.medianBlur(img_noisy2,3)
    WBil = cv2.bilateralFilter(img_noisy2,125,20,20) 

    print("Masque WMed : \n" , WMed)

    #------------------------
    # Filtrage :
    #------------------------

    # imfm100 = cv2.filter2D(img_noisy1, cv2.CV_32F, WG1D)
    imfm200 = cv2.filter2D(img_noisy1, cv2.CV_32F, WG2D)

    imfm1 = cv2.filter2D(img_noisy2, cv2.CV_32F, W3_3)
    imfm2 = cv2.filter2D(img_noisy2, cv2.CV_32F, W11_11)

    Gx = cv2.filter2D(img, cv2.CV_32F, Wx)
    Gy = cv2.filter2D(img, cv2.CV_32F, Wy)

    #------------------------
    # Calculs :
    #------------------------

    G_norme = (Gx*Gx + Gy*Gy)**(1/2)
    Orientation = np.arctan2(Gx,Gy)

    print("Norme : \n" , G_norme)
    print("Orientation : \n" , Orientation)

    #------------------------
    # Affichage du résultat : 
    #------------------------

    plt.subplot(231) 
    plt.imshow(img, 'gray',vmin=0, vmax=255)
    plt.title('Image initiale') 

    plt.subplot(232)
    img_noisy2 = gauss_noise(img)
    plt.imshow(img_noisy2, 'gray',vmin=0, vmax=255)
    plt.title('Bruitée par Gauss')

    # plt.subplot(233)
    # plt.imshow(imfm1, 'gray',vmin=0, vmax=255)
    # plt.title('Filtre Moyen 3*3')

    plt.subplot(234)
    plt.imshow(WMed, 'gray',vmin=0, vmax=255)
    plt.title('Filtre Médian')

    plt.subplot(235)
    plt.imshow(WBil, 'gray',vmin=0, vmax=255)
    plt.title('Filtre Bilatéral')

    # plt.subplot(234)
    # plt.imshow(Gx, 'gray',vmin=0, vmax=255)
    # plt.title('Gx')

    # plt.subplot(235)
    # plt.imshow(Gy,'gray',vmin=0, vmax=255)
    # plt.title('Gy')
    
    # plt.subplot(236)
    # plt.imshow(Orientation,'gray',vmin=0, vmax=255)
    # plt.title('arctan()')

    plt.subplot(233)
    plt.imshow(imfm2, 'gray',vmin=0, vmax=255)
    plt.title('Image Filtre Moyen 11*11')

    # plt.subplot(224)
    # plt.imshow(imfm100, 'gray',vmin=0, vmax=255)
    # plt.title('Image Corrigée par W1')

    # plt.subplot(235)
    # plt.imshow(imfm200, 'gray',vmin=0, vmax=255)
    # plt.title('Image Corrigée par W2')

    # plt.subplot(222)
    # plt.imshow(img_noisy1, 'gray',vmin=0, vmax=255)
    # plt.title('Image bruitée par SP')

    plt.show()


if __name__ == "__main__":
    main()
