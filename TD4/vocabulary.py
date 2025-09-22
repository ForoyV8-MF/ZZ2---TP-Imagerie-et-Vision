# -*-coding:UTF8 -*
#------------------------------------------------------------------
# vocabulary : functions to build the vocabulary of visual word using kmeans clustering
#------------------------------------------------------------------
"""
@author: C. Teulière
"""
import cv2
from matplotlib import pyplot as plt
import numpy as np
import sys
import joblib
from sklearn.cluster import KMeans
import glob

from siftDescriptors import computeAllDescriptors


###############################################################
def buildVocabulary(data_path, num_clusters=500):

    categories, cats_dict = computeAllDescriptors(data_path)

    #-----------------------------------------
    # Construction du tableau des descripteurs
    #-----------------------------------------  
    des_vector = cats_dict[categories[0]]['des']
    for c in categories[1:]:
        curr_des = cats_dict[c]['des']
        des_vector = np.append(des_vector, curr_des, axis=0)

    print("Dimension du tableau de descripteurs : ", des_vector.shape)

    #---------------------------------
    # Clustering pour obtenir le VBOW
    #---------------------------------    
    print("\n---------------------------------------------------")
    print("Clustering des", len(des_vector), "descripteurs en", num_clusters, "mots visuels.")

    #TODO COMPLETER !!!

    kmeans = KMeans(num_clusters,n_init='auto',random_state=None)
    kmeans.fit(des_vector)

    return kmeans # renvoi des données de clustering (kmeans)


###############################################################
# Si le fichier est exécuté comme un script 
if __name__ == "__main__":
    data_path = "Dataset/"
    kmeans = buildVocabulary(data_path)
    #-----------------------------------------------
    # Sauvegarde du vocabulaire
    #-----------------------------------------------
    save_path = "./Vocabulary/kmeans_vocabulary/kmeans_voc"
    print("Sauvegarde du vocabulaire dans", save_path)
    joblib.dump(kmeans, save_path)