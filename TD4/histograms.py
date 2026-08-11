# -*-coding:UTF8 -*
#------------------------------------------------------------------
# Histograms: functions to compute histogram of visual word frequencies
#------------------------------------------------------------------

"""
@author: C. Teulière
"""

import cv2
from matplotlib import pyplot as plt
import numpy as np
import glob
import joblib
from os import path
from sklearn.cluster import KMeans

from siftDescriptors import calcDescripteurs
from vocabulary import buildVocabulary

###############################################################
# Fonction d'affichage d'une image et de son histogramme
def showHist(h, img_name, title = "Image et son Histogramme"):

    plt.subplot(211)
    img = cv2.imread(img_name)
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))

    plt.subplot(212)
    plt.bar(np.arange(len(h)), h, color='r')
    plt.title(title)

    plt.show()

###############################################################
# Fonction d'affichage d'histogrammes
def showHistList(hist_vector, k):

    # n = min(hist_vector.shape[0], k.shape[0]) # Nombre d'histogrammes à afficher

    n = 3 # Nombre d'histogrammes à afficher
    l = hist_vector.shape[1]

    for idx in range(n):
        plt.subplot(n, 1, idx+1)
        plt.bar(np.arange(l), hist_vector[idx], color='g')

    plt.show()

###############################################################
def calcHistFromDataset(data_path):

    if path.exists("Vocabulary/kmeans_vocabulary/kmeans_voc"):
        kmeans = joblib.load("Vocabulary/kmeans_vocabulary/kmeans_voc")
    else:
        kmeans = buildVocabulary(data_path, 500)

    vocab_size = len(kmeans.cluster_centers_)
    print("Taille du vocabulaire : ", vocab_size)

    #------------------------
    # Lecture des catégories
    #------------------------

    categories = glob.glob(data_path + "*") # Récupération des sous-répertoires qui constituent les catégories
    categories = [i.split("/")[-1] for i in categories] # Récupére le nom des catégories uniquement

    print("Categories : ", categories)

    # Counting number of images
    num_images = 0

    for c in categories:
        num_images += len(glob.glob(data_path + c + "/*"))

    #-----------------------------------------------
    # Compute histograms
    #-----------------------------------------------

    hist_vector = np.zeros((num_images, vocab_size)) 
    hist_pos = 0 
    targets = []

    sift = cv2.SIFT_create()
    print("Calcul des descripteurs pour chaque catégorie ... \n")

    for c in categories:

        print("Calcul des descripteurs pour la catégorie", c)
        c_image_names = glob.glob(data_path + c + "/*.jpg") + glob.glob(data_path + c + "/.png")

        for name in c_image_names:   
            kp_i, des_i = calcDescripteurs(name, sift)

            # Calcul de l'histogramme pour l'image courante

            hist_i = np.zeros(vocab_size)

            for i in des_i:
                word = kmeans.predict(i.reshape(1,128)) # Trouver automatiquement le cluster associé
                hist_i[word[0]] += 1

            # Normalise l'histogramme
            hist_i = hist_i / hist_i.sum()

            # (hist_i = sklearn.preprocessing.normalize(hist_i))

            hist_vector[hist_pos] = hist_i 
            targets.append(c) 
            hist_pos += 1
  
    print("\n---------------------------------------------------")

    print("shape hist_vector : ", hist_vector.shape)

    return hist_vector, targets

if __name__ == "__main__":

    data_path = "Dataset/"

    hist_vector, targets = calcHistFromDataset(data_path)
    save_file = "Vocabulary/histograms/histograms_data"

    joblib.dump(hist_vector, save_file)

    showHistList(hist_vector, targets)
