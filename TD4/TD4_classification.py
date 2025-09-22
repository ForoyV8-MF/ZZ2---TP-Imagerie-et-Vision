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
# prédiction par la méthode de la plus proche moyenne
# arguments : histogramme à classer, vecteurs des moyennes de
# chaque catégorie et catégories correspondantes
###############################################################
def ppmoy_predict (hist, moy, categories):

    #TODO Completer

    minimum = 0

    for t in range(len(moy)): # ou len(moy) = categories
        dist = linalg.norm(hist-moy[t])
        if(dist<minimum)
            minimum = dist
            index_min = t
    
    prediction = hist[t]

    return prediction


###############################################################
# prédiction par la méthode du plus proche voisin
# arguments : histogramme à classer, vecteurs des histogrammes
# de la base de données et annotations correspondantes
###############################################################
def nn_predict(hist, hist_vect, targets):

    #TODO Completer

    for l in 

    return prediction


###############################################################
# Fonction utilitaire d'affichage d'une image à partir du nom 
# du fichier et du titre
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
    data_path = "Dataset/"  # Chemin vers le dataset
    if path.exists("Vocabulary/km_vocabulary"):  # Si le vocabulaire existe déjà
        print("Chargement du vocabulaire")
        bag = joblib.load("Vocabulary/km_vocabulary") # chargement du vocabulaire
    else:  # sinon il faut le construire
        print("Construction du vocabulaire")
        bag = buildVocabulary(data_path, 500) # cette fonction sera à compléter
        save_path = "Vocabulary/km_vocabulary"        
        joblib.dump(bag, save_path)
    vocab_size = len(set(bag.labels_)) 

    categories = glob.glob(data_path + "*") # récupération des sous-répertoires qui constituent les catégories
    categories = [i.split("/")[-1] for i in categories] # récupération du nom des catégories uniquement

    #------------------------------------------------------------------
    # Calcul des vecteurs descripteurs pour chaque image d'entrainement
    # (Histogrammes de fréquence des mots visuels pour chaque image)
    #------------------------------------------------------------------
    
    histVect, targets = calcHistFromDataset(data_path)

    #--------------------------------
    # Entrainement d'un classifieur
    #--------------------------------

    #TODO Completer

    calcDescripteurs

    #----------------------------------
    # Prédiction sur images test
    #----------------------------------
    test_path = "TestImages/" # chemin vers les images de test
    test_image_names = glob.glob(test_path + "/*.jpg") + glob.glob(test_path + "/.png")
    
    # Initialisation d'un détecteur
    detecteur = #TODO Completer

    # parcours de tous les fichiers d'images du dossier de test
    for name in test_image_names: 
        #---------------------------------------------
        # Détection de points d'intérêt et calcul des descripteurs sur l'image
        kp, des = calcDescripteurs(name, detecteur)
        
        #---------------------------------------------
        # Calcul de l'histogramme des mots visuels

        # TODO Completer

        # hist = np.zeros(...#Completer) # initialisation de l'histogramme
        
        # parcours des points d'intérêt
        
        # récupérer le mot le plus proche du descripteur dans le vocabulaire

        mot = 
        
        # normaliser l'histogramme

        #--------------------------------------------
        # Prédire à partir du classifieur
        prediction = #TODO Completer

        showImg(name, "Prédiction : "+ prediction)
        print(name," : classe prédite :", prediction)
        print("\n---------------------------------------------------")

 
if __name__ == "__main__":
    main()

