# -*-coding:UTF8 -*
#------------------------------------------
# TD3 Détection de points caractéristiques
#------------------------------------------

"""
@author: T. Chateau & C. Teulière
"""

import cv2
from matplotlib import pyplot as plt
import numpy as np
import sys

#------------------------------------------
# Non Maxima Suppression
#------------------------------------------
def Non_Maxima_Suppression(S):

    W1 = np.array([\
        (1, 0, 0),\
        (0, -1, 0),\
        (0, 0, 0)]\
        ,dtype = float)

    C1 = cv2.filter2D(S, cv2.CV_32F, W1) < 0

    W2 = np.array([\
        (0, 1, 0),\
        (0, -1, 0),\
        (0, 0, 0)]\
        ,dtype = float)

    C2 = cv2.filter2D(S, cv2.CV_32F, W2) < 0

    W3 = np.array([\
        (0, 0, 1),\
        (0, -1, 0),\
        (0, 0, 0)]\
        ,dtype = float)

    C3 = cv2.filter2D(S, cv2.CV_32F, W3) < 0

    W4 = np.array([\
        (0, 0, 0),\
        (1, -1, 0),\
        (0, 0, 0)]\
        ,dtype = float)

    C4 = cv2.filter2D(S, cv2.CV_32F, W4) < 0

    W5 = np.array([\
        (0, 0, 0),\
        (0, -1, 1),\
        (0, 0, 0)]\
        ,dtype = float)

    C5 = cv2.filter2D(S, cv2.CV_32F, W5) < 0

    W6 = np.array([\
        (0, 0, 0),\
        (0, -1, 0),\
        (1, 0, 0)]\
        ,dtype = float)

    C6 = cv2.filter2D(S, cv2.CV_32F, W6) < 0

    W7 = np.array([\
        (0, 0, 0),\
        (0, -1, 0),\
        (0, 1, 0)]\
        ,dtype = float)

    C7 = cv2.filter2D(S, cv2.CV_32F, W7) < 0

    W8 = np.array([\
        (0, 0, 0),\
        (0, -1, 0),\
        (0, 0, 1)]\
        ,dtype = float)

    C8 = cv2.filter2D(S, cv2.CV_32F, W8) < 0

    Sf = C1 & C2 & C3 & C4 & C5 & C6 & C7 & C8

    return Sf

#######################
# Fonction Principale
#######################
def main():

    #------------------------
    # Chargement de l'image
    #------------------------

    if len(sys.argv) > 1:
        filename = "../images/"+sys.argv[1]+".jpg" # Récupère le nom du fichier s'il est donné en argument, exemple: python3 TD2_filtrage.py "nomimage"
    else:
        filename = "../images/toy1.jpg" # Image par défaut

    im = cv2.imread(filename)
    img = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY) # Conversion en niveaux de gris

    #------------------------
    # Calcul des Gradients
    #------------------------

    #TODO # Définition des noyaux

    Wgx = np.array([[-1,0,1],
                    [-2,0,2],
                    [-1,0,1]])

    Wgy = Wgx.transpose()

    # Gradients selon Ix et Iy :
    Ix = cv2.filter2D(img, -1, Wgx)
    Iy = cv2.filter2D(img, -1, Wgy)

    #---------------------------------
    # Calcul de la matrice de Harris :
    #---------------------------------

    #TODO # Carrés des Gradients

    Ixx = Ix ** 2
    Iyy = Iy ** 2
    Ixy = Ix * Iy

    # Filtre 3*3 Simple
    W3_3 =  (1/9) * np.ones((3,3))

    # Filtre Gaussien
    kernel_size = 7
    sigma = 2
    WG1D = cv2.getGaussianKernel(kernel_size, sigma)
    WG2D = WG1D @ np.transpose(WG1D)

    # Convolution par un filtre Moyenneur
    M11 = cv2.filter2D(Ixx, -1, W3_3)
    M22 = cv2.filter2D(Iyy, -1, W3_3)
    M12 = cv2.filter2D(Ixy, -1, W3_3)
    M21 = M12

    # Et nous obtenons les 4 coefficients de la matrice de Harris

    #----------------------------
    # Calcul du score de Harris :
    #----------------------------

    # TODO # Calcul de la Trace et du Déterminant.
    # NE SONT PAS DES SCALAIRES. Ce sont des calculs pour chaque pixel.
    k = 0.04
    trace = M11 + M22
    det = M11 * M22 + M12 * M21

    print("Paramètre : ", k)
    
    #TODO # Tableaux des Scores
    R = det - k * (trace**2)

    #--------------------------
    # Seuillage et Non Maxima Supression
    #--------------------------

    # Seuillage par rapport à une fraction du score max
    thresh = 0.1 * np.max(R) # Tolérance
    mask_S = (R > np.max(R) - thresh)
    S = R * mask_S

    print("Tolérance : ", thresh)
    print("Score Maximum : ", np.max(R.flatten()))

    non_maxima_supressed_S = Non_Maxima_Suppression(S.astype(np.float32)) # Supression des Non-Maxima
    ptsc, ptsl = np.nonzero(non_maxima_supressed_S) # Récupération des Coordonnées (/!\ Renvoit colonnes PUIS lignes)

    print("Nombre de Points retenus : ", np.shape(ptsc)[0])
    print("Coordonnées : \n", ptsl, "\n", ptsc)

    #--------------------------
    # Mise en évidence des Points Caractéristiques
    #--------------------------

    corners_spotted_img = im.copy()

    for corner in range(np.shape(ptsl)[0]):
        cv2.circle(corners_spotted_img, (int(ptsl[corner]), int(ptsc[corner])), radius = 3, color = (255, 0, 0))

    #------------------------
    # Version Open CV 
    #------------------------ 

    # Tableaux de points et de Keypoints
    Pts = cv2.goodFeaturesToTrack(img, maxCorners = 300, qualityLevel = 0.01, minDistance = 4, useHarrisDetector = True, k = 0.04)
    harris_pts = [cv2.KeyPoint(x[0,0],x[0,1],1) for x in Pts]

    print("\nNombre de Points retenus par OPENCV : ", np.shape(Pts)[0])
    print("Coordonnées OPENCV : \n", Pts)

    # OPENCV notifie lui-même les points # None : Crée une nouvelle image
    harris_pts_image = cv2.drawKeypoints(im, harris_pts, None, color = (255, 0, 0), flags = cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)

    #------------------------
    # Affichage du résultat : 
    #------------------------

    plt.subplot(331)
    plt.imshow(im, 'gray',vmin=0, vmax=255)
    plt.title('Image Originale')

    plt.subplot(332)
    plt.imshow(img, 'gray',vmin=0, vmax=255)
    plt.title('Image Niveaux de Gris')

    plt.subplot(333)
    plt.imshow(Ix, 'gray',vmin=0, vmax=255)
    plt.title('Sobel Ix')

    plt.subplot(334)
    plt.imshow(Iy, 'gray',vmin=0, vmax=255)
    plt.title('Sobel Iy')

    plt.subplot(335)
    plt.imshow(R)
    plt.title('Scores de Harris')

    plt.subplot(336) 
    plt.imshow(S)
    plt.title('Après Seuillage du Score')

    plt.subplot(337)
    plt.imshow(non_maxima_supressed_S)
    plt.title('Après Supression des Non Maxima')

    plt.subplot(338)
    plt.imshow(corners_spotted_img)
    plt.title('Coins Caractéristiques')

    plt.subplot(339)
    plt.imshow(harris_pts_image)
    plt.title('Version Open CV')

    plt.show()
 
if __name__ == "__main__":
    main()
