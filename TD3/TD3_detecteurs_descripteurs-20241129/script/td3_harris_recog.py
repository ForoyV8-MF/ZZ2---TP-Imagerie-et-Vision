# -*-coding:UTF8 -*
#------------------------------------------
# TD3 descripteurs
#------------------------------------------

"""
@author: T. Chateau & C. Teulière
"""

import cv2
from matplotlib import pyplot as plt
import numpy as np

###############################################################
def main():

    #------------------------
    # Chargement des Images
    #------------------------

    filenameref = "../images/toys.jpg"
    filenametest = "../images/toy_rot.jpg"

    imgrefcol = cv2.imread(filenameref)
    imgtestcol = cv2.imread(filenametest)

    # Conversions en niveaux de gris
    imgref = cv2.cvtColor( imgrefcol, cv2.COLOR_BGR2GRAY )
    imgtest = cv2.cvtColor( imgtestcol, cv2.COLOR_BGR2GRAY )

    #------------------------------------
    # Calcul des Points et Descripteurs
    #------------------------------------

    # Calcul des points d'intérêt avec des fonctions OpenCV
    harris_ref = cv2.goodFeaturesToTrack(imgref,maxCorners = 300, qualityLevel = 0.01, minDistance = 4, useHarrisDetector=True, k=0.04)
    kp_ref_harris = [cv2.KeyPoint(x[0,0], x[0,1], 1) for x in harris_ref]

    # Choix de la fonction (SIFT, KAZE, ORB)
    alg = cv2.SIFT_create()    

    kp_ref, ds_ref = alg.compute(imgref, kp_ref_harris) # Calcul des descripteurs

    kpr, dr = alg.detectAndCompute(imgref, None) # Calcul des KeyPoints et des descripteurs DS associés
    kpt, dt = alg.detectAndCompute(imgtest, None)

    imgrefcol = cv2.drawKeypoints(imgrefcol, kp_ref_harris, None, color = (255, 0, 0), flags = cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
    imgtestcol = cv2.drawKeypoints(imgtestcol, kp_ref_harris, None, color = (255, 0, 0), flags = cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)

    #------------
    # Matching
    #------------

    # Choix de l'alhorithme
    bf = cv2.BFMatcher(cv2.NORM_L2, crossCheck = True)

    # Match des descripteurs
    matches = bf.match(dr, dt)

    # Classement des appariements en fonction de la distance
    matches = sorted(matches, key = lambda x:x.distance)

    #------------------------
    # Affichage du résultat
    #------------------------ 

    # Affichage des 10 premiers matchs
    imgres = cv2.drawMatches(imgrefcol, kpr, imgtestcol, kpt, matches[:10], None, flags = 2)

    plt.subplot(321)
    plt.imshow(imgref)
    plt.title('Image de Référence')

    plt.subplot(322)
    plt.imshow(imgtest)
    plt.title('Image de Test')

    plt.subplot(323)
    plt.imshow(imgres)
    plt.title('Résultat')
    plt.show()
 
if __name__ == "__main__":
    main()

