# -*-coding:UTF8 -*
#------------------------------------------------------------------
# histograms: functions to compute histogram of visual word frequencies
#------------------------------------------------------------------
"""
@author: C. Teulière
"""
import cv2
from matplotlib import pyplot as plt
import numpy as np
import sys
import glob
import joblib
import os.path
from os import path
from sklearn.cluster import KMeans

from siftDescriptors import calcDescripteurs

###############################################################
# Fonction d'affichage d'histogrammes
def showHistList(hist_vector,k):
    n = min(hist_vector.shape[0],k)
    l = hist_vector.shape[1]
    for idx in range(n):
        plt.subplot(n,1,idx+1)
        plt.bar(np.arange(l), hist_vector[idx], color='g')

    plt.show()

###############################################################
# Fonction d'affichage d'une image et de son histogramme
def showHist(h, img_name, title = "image et son histogramme"):
    plt.subplot(211)
    img = cv2.imread(img_name)    
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    plt.subplot(212)
    plt.bar(np.arange(len(h)), h, color='r')
    plt.title(title)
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
    categories = glob.glob(data_path + "*") # récupération des sous-répertoires qui constituent les catégories
    categories = [i.split("/")[-1] for i in categories] # récupération le nom des catégories uniquement
    print("categories : ", categories)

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
    print("Calcul des descripteurs pour chaque catégorie...")
    for c in categories:
        print("Calcul des descripteurs pour la catégorie", c)
        c_image_names = glob.glob(data_path + c + "/*.jpg") + glob.glob(data_path + c + "/.png")
        for name in c_image_names:   
            kp_i, des_i = calcDescripteurs(name, sift)

            # calcul de  l'histogramme pour l'image courante

            hist_i = np.zeros(vocab_size)
            for i in des_i:
                word = kmeans.predict(i.reshape(1,128)) # Trouver le cluster associé
                hist_i[word[0]] += 1

            #TODO : Compléter ici le calcul de hist_i
            # pas besoin, tout dans la boucle

            # normaliser l'histogramme

            hist_i = hist_i/hist_i.sum()

            # normalized, arra = sklearn.preprocessing.normalize(hist_i)

            hist_vector[hist_pos] = hist_i 
            targets.append(c) 
            hist_pos += 1  
  
    print("\n---------------------------------------------------")

    print("shape hist_vector : ", hist_vector.shape)

    return hist_vector, targets

 
if __name__ == "__main__":
    data_path = "Dataset/"
    hist_vector, targets = calcHistFromDataset(data_path)
    save_file = "Vocabulary/histvect"
    joblib.dump(hist_vector, save_file)

