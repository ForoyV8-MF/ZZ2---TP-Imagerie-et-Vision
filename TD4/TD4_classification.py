# -*-coding:UTF8 -*
#------------------------------------------
# TD4 VBOW
#------------------------------------------

"""
@author: C. Teulière
"""

import cv2
from matplotlib import pyplot as plt
import numpy as np
from numpy import linalg
import sys
import glob
import joblib
import os.path
from os import path
from sklearn.cluster import KMeans
from sklearn import svm

from vocabulary import buildVocabulary
from histograms import calcHistFromDataset, showHist
from siftDescriptors import calcDescripteurs

###############################################################
# Prédiction par la méthode de la plus proche moyenne
# Arguments : Histogramme à classer / Vecteurs des moyennes de chaque catégorie correspondante / Catégories
###############################################################
def ppmoy_predict(hist, moy, categories):

    #TODO Compléter

    print(hist, moy, categories)

    minimum = np.max(moy)

    for m in range (len(moy)): 

        dist = linalg.norm(hist - moy[m])

        if(dist < minimum):
            minimum = dist
            index_min = m

    prediction = categories[index_min]

    return prediction

###############################################################
# Prédiction par la méthode du plus proche voisin
# Arguments : Histogramme à classer / Vecteurs des histogrammes de la base de données / Annotations correspondantes
###############################################################
def nn_predict(hist, hist_vect, targets):

    #TODO Compléter

    minimum = np.max(hist_vect)

    for l in range(len(hist_vect)):

        dist = linalg.norm(hist - hist_vect[l])

        if(dist < minimum):
            minimum = dist
            index_min = l

        prediction = targets[index_min]

    return prediction


###############################################################
# Fonction utilitaire d'affichage d'une image à partir du nom du fichier et du titre
###############################################################
def showImg(img_name, title = "image"):

    img = cv2.imread(img_name)    
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))    
    plt.title(title)

    plt.show()

###############################################################
def main():

    #----------------------------
    # Construction du vocabulaire
    #----------------------------

    data_path = "Dataset/" # Chemin vers le dataset

    if path.exists("Vocabulary/kmeans_vocabulary/kmeans_voc"):  # Si le vocabulaire existe déjà
        print("Chargement du vocabulaire")
        bag = joblib.load("Vocabulary/kmeans_vocabulary/kmeans_voc") # Chargement du vocabulaire

    else:  # Sinon, il faut le construire
        print("Construction du vocabulaire")
        bag = buildVocabulary(data_path, 500)
        save_path = "Vocabulary/kmeans_vocabulary/kmeans_voc"
        joblib.dump(bag, save_path)

    vocab_size = len(set(bag.labels_)) 

    categories = glob.glob(data_path + "*") # Récupération des sous-répertoires qui constituent les catégories
    categories = [i.split("/")[-1] for i in categories] # Récupére le nom des catégories uniquement

    #------------------------------------------------------------------
    # Calcul des vecteurs descripteurs pour chaque image d'entrainement
    # (Histogrammes de fréquence des mots visuels pour chaque image)
    #------------------------------------------------------------------

    histVect, targets = calcHistFromDataset(data_path)

    #--------------------------------
    # Entraînement d'un classifieur
    #--------------------------------

    #TODO Compléter

    Classifieur = svm.SVC(kernel='linear')
    Classifieur.fit(histVect, targets)

    #----------------------------------
    # Prédiction sur images test
    #----------------------------------

    test_path = "TestImages/" # Chemin vers les images de test
    test_image_names = glob.glob(test_path + "/*.jpg") + glob.glob(test_path + "/.png")

    # Initialisation d'un détecteur
    #TODO Compléter
    detecteur = cv2.SIFT_create()

    # Parcours de tous les fichiers d'images du dossier de test
    for name in test_image_names: 

        #---------------------------------------------
        # Détection de points d'intérêt et calcul des descripteurs sur l'image
        #---------------------------------------------

        kp, des = calcDescripteurs(name, detecteur)

        #---------------------------------------------
        # Calcul de l'histogramme des mots visuels
        #---------------------------------------------

        # TODO Compléter

        # Initialisation de l'histogramme
        hist = np.zeros(vocab_size)

        # Parcours des points d'intérêt
        for descriptor in des:
            distances = np.linalg.norm(bag.cluster_centers_ - descriptor, axis=1)

            # Récupérer le mot le plus proche du descripteur dans le vocabulaire
            mot_proche = np.argmin(distances)
            hist[mot_proche] += 1

        # Normalisation de l'histogramme
        hist = hist / np.sum(hist)

        #--------------------------------------------
        # Prédire à partir du Classifieur
        #--------------------------------------------

        #TODO Compléter
        prediction = Classifieur.predict([hist])[0]

        showImg(name, "Prédiction : "+ prediction)
        print(name," : classe prédite :", prediction)
        print("\n---------------------------------------------------")


if __name__ == "__main__":
    main()
