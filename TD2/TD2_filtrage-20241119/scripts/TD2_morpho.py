# -*-coding:UTF8 -*
#-------------------------
# TD Morphologie
#@author: cteuliere
#-------------------------

import numpy as np
import cv2
from matplotlib import pyplot as plt
import sys


###############################################################
# Usage : python3 TD2_morpho.py "nomdelimage.bmp"
###############################################################
def main():    
    #------------------------
    # Chargement de l'image
    #------------------------
    if len(sys.argv) > 1:
        filename = "../images/"+sys.argv[1] #Récupère le nom du fichier s'il est donné en argument
    else:
        filename = "../images/scene.png" #Image par défaut
    img = cv2.imread(filename) #Lecture d'une image avec OpenCV
    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) # Conversion en niveaux de gris

    #------------------------
    # Binarisation (seuillage)
    #------------------------
    threshold = 70 
    ret,imb = cv2.threshold(img,threshold,255,cv2.THRESH_BINARY_INV)

    #-------------------------------------
    # Définition de l'élément structurant
    #-------------------------------------
    element = np.ones((5,5),np.uint8)

    #selement = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (12,12))
    ##MORPH_RECT, MORPH_ELLIPSE, MORPH_CROSS

    #---------------------------
    # Opérations morphologiques
    #---------------------------
    erosion1 = cv2.erode(imb,np.ones((3,3)))
    erosion2 = cv2.erode(imb,np.ones((7,7)))


    #-------------------------
    # Affichage du résultat : 
    #-------------------------
    plt.subplot(221) 
    plt.imshow(img, 'gray',vmin=0, vmax=255)
    plt.title('Image initiale')   
    
    plt.subplot(222) 
    plt.imshow(imb, 'gray',vmin=0, vmax=255)
    plt.title('Image binaire')
    
    plt.subplot(223) 
    plt.imshow(erosion1, 'gray',vmin=0, vmax=255)
    plt.title('Erosion 3*3')

    plt.subplot(224) 
    plt.imshow(erosion2, 'gray',vmin=0, vmax=255)
    plt.title('Erosion 7*7')

    #plt.subplot(223) 
    #plt.imshow(erosion1, 'gray',vmin=0, vmax=255)
    #plt.title('Résultat érosion') 
    
    # plt.subplot(224) 
    # plt.imshow(closing, 'gray',vmin=0, vmax=255)
    # plt.title('Résultat fermeture')  
 
    plt.show()
 
if __name__ == "__main__":
    main()
