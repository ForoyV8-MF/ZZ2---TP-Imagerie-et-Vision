# -*-coding:UTF8 -*
#-------------------------
# TD Morphologie
# @author: cteuliere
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
        filename = "../images/"+sys.argv[1] # Récupère le nom du fichier s'il est donné en argument
    else:
        filename = "../images/scene.png" # Image par défaut

    img = cv2.imread(filename) # Lecture d'une image avec OpenCV
    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) # Conversion en niveaux de gris

    #------------------------
    # Binarisation (Seuillage)
    #------------------------

    threshold = 70 
    ret, imb = cv2.threshold(img, threshold, 255, cv2.THRESH_BINARY_INV)

    #-------------------------------------
    # Définition de l'élément structurant
    #-------------------------------------

    element = np.ones((5,5), np.uint8)
    selement = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (12,12))

    # MORPH_RECT, MORPH_ELLIPSE, MORPH_CROSS, etc ...

    #---------------------------
    # Opérations Morphologiques
    #---------------------------

    Kernel_3_3 = np.ones((3,3))
    Kernel_7_7 = np.ones((7,7))

    erosion1 = cv2.erode(imb, Kernel_3_3)
    erosion2 = cv2.erode(imb, Kernel_7_7)

    opening = cv2.morphologyEx(imb, cv2.MORPH_OPEN , Kernel_7_7)
    closing = cv2.morphologyEx(imb, cv2.MORPH_CLOSE , Kernel_7_7)

    # L'assiette a toujours une tâche blanche à l'intérieur : c'est ce qui faut corriger.

    ellipsis_filling = cv2.morphologyEx(erosion1, cv2.MORPH_CLOSE, selement)
    # Faire une Fermeture avec l'élément structurant MORPH_ELLIPSE semble fonctionner.
    # Je fais ça sur l'érosin 3_3 car le trou est présent et les parasites à gauche sont absents.

    #---------------------------
    # Extraction de Contours Internes et Externes
    #---------------------------

    eroded_ellipsis_filling = cv2.erode(ellipsis_filling, Kernel_3_3, iterations = 1)
    # Réduit légèrement la taille de l'assiette de 1 pixel. Marche bien avec un noyau 3_2 je trouve

    contours_externes = ellipsis_filling - eroded_ellipsis_filling
    # Ce qui permet de "retirer l'intérieur" et d'obtenir un contour externe

    dilated_ellipsis_filling = cv2.dilate(ellipsis_filling, Kernel_3_3, iterations = 1)
    # Augmente légèrement la taille de l'assiette de 1 pixel. Marche bien avec un noyau 3_2 je trouve

    contours_internes = ellipsis_filling - dilated_ellipsis_filling
    # Ce qui permet de "retirer l'intérieur" et d'obtenir un contour interne

    #---------------------------
    # Calculs des contours
    #---------------------------

    # Maintenant qu'il ne reste que des contours fins idéalement d'épaisseur 1 pixel, il suffit de compter les pixels blancs.

    external_perimeter = 0
    internal_perimeter = 0

    for i in contours_externes:
            for j in i:
                if (j == 255):
                    external_perimeter += 1

    for i in contours_externes:
            for j in i:
                if (j == 255):
                    internal_perimeter += 1
    
    print("Périmètre Externe : ", external_perimeter)
    print("Périmètre Interne : ", internal_perimeter)

    #-------------------------
    # Affichage du résultat : 
    #-------------------------

    plt.subplot(431) 
    plt.imshow(img, 'gray',vmin=0, vmax=255)
    plt.title('Image initiale')   

    plt.subplot(432) 
    plt.imshow(imb, 'gray',vmin=0, vmax=255)
    plt.title('Image issue du Seuillage')

    plt.subplot(433) 
    plt.imshow(erosion1, 'gray',vmin=0, vmax=255)
    plt.title('Erosion 3*3')

    plt.subplot(434) 
    plt.imshow(erosion2, 'gray',vmin=0, vmax=255)
    plt.title('Erosion 7*7')

    plt.subplot(435) 
    plt.imshow(opening, 'gray',vmin=0, vmax=255)
    plt.title('Ouverture')

    plt.subplot(436) 
    plt.imshow(closing, 'gray',vmin=0, vmax=255)
    plt.title('Fermeture')

    plt.subplot(437) 
    plt.imshow(ellipsis_filling, 'gray',vmin=0, vmax=255)
    plt.title('Remplissage d\'Ellipse')

    plt.subplot(438) 
    plt.imshow(contours_externes, 'gray',vmin=0, vmax=255)
    plt.title('Contours Externes')

    plt.subplot(439) 
    plt.imshow(contours_externes, 'gray',vmin=0, vmax=255)
    plt.title('Contours Internes')
 
    plt.show()
 
if __name__ == "__main__":
    main()
