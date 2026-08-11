# -*-coding:UTF8 -*
#------------------------------------------------------------------
# SiftDescriptors : functions to extract sift features from dataset
#------------------------------------------------------------------

"""
@author: C. Teulière
"""

import cv2
from matplotlib import pyplot as plt
import numpy as np
import glob
import joblib

###############################################################
# Fonction de calcul des descripteurs d'une image
# img_name : nom complet de l'image (avec le chemin)
# detector : OpenCV feature2D (voir doc opencv ou TD3)
def calcDescripteurs(img_name, detector):

    # Chargement de l'image
    img = cv2.imread(img_name, cv2.IMREAD_GRAYSCALE)

    #TODO Compléter
    keypoints, descriptors = detector.detectAndCompute(img, None)  # Calcul des points et des descripteurs 

    return keypoints, descriptors

###############################################################
# Fonction de calcul des descripteurs pour une liste d'images
def calcListDescripteurs(img_list, detector):

    # Calcul des descripteurs sur la première image avant la boucle
    kp_vector, des_vector = calcDescripteurs(img_list[0], detector)

    # Parcours des images
    for name in img_list[1:]:
        kp_i, des_i = calcDescripteurs(name, detector) # Calcul des points et des descripteurs SIFT
        kp_vector = np.append(kp_vector, kp_i, axis=0)
        des_vector = np.append(des_vector, des_i, axis=0)

    print("Shape Vector Description : ", des_vector.shape)

    return (kp_vector, des_vector)

###############################################################
def computeAllDescriptors(data_path):

    #------------------------
    # Lecture des catégories
    #------------------------
    
    categories = glob.glob(data_path + "*") # Récupération des sous-répertoires qui constituent les catégories
    categories = [i.split("/")[-1] for i in categories] # Récupére le nom des catégories uniquement

    print("Categories : ", categories)
    print("\n-------------------")

    #-----------------------------------------------
    # Calcul des descripteurs pour chaque catégorie
    #-----------------------------------------------

    # Création d'un dictionnaire (au sens python) contenant chaque catégories, ses points d'intérêts et ses descripteurs
    cats_dict = {c: dict.fromkeys(['kp', 'des']) for c in categories} 

    sift = cv2.SIFT_create()
    print("Calcul des descripteurs pour chaque catégorie ... \n")

    for c in categories:
        print("Calcul des descripteurs pour la catégorie", c)
    
        # Récupère toutes les images
        image_names = glob.glob(data_path + c + "/*.jpg") + glob.glob(data_path + c + "/.png")
        kp_vector, des_vector = calcListDescripteurs(image_names, sift)
        print("Nombre de points d'intérêts pour la catégorie ", c, " : ", len(kp_vector))

        # Stockage des descripteurs de la catégorie
        cats_dict[c]['kp'] = kp_vector
        cats_dict[c]['des'] = des_vector
        
        print("Catégorie ", c, "/ Nombre de points :", len(cats_dict[c]['kp']))
        print("\n------------------------------------")

    return categories, cats_dict

def showKeypoints(img_path, kp_vector):

    # Chargement de l'image
    img = cv2.imread(img_path)

    # Dessin des points d'intérêts sur l'image
    img_kp = cv2.drawKeypoints(img, kp_vector, None, color = (255, 0, 0))

    # Affichage de l'image avec les points d'intérêts
    plt.imshow(img_kp)
    plt.title("Keypoints Example")
    plt.show()

###############################################################
# Si le fichier est exécuté comme un script 
if __name__ == "__main__":

    data_path = "Dataset/"

    dahlia_example = data_path + "dahlia/image_02922.jpg"
    paradis_example = data_path + "paradis/image_03285.jpg"
    chardon_example = data_path + "chardon/image_06061.jpg"

    kp_dahlia_example, des_dahlia_example = calcDescripteurs(dahlia_example, cv2.SIFT_create())
    kp_paradis_example, des_paradis_example = calcDescripteurs(paradis_example, cv2.SIFT_create())
    kp_chardon_example, des_chardon_example = calcDescripteurs(chardon_example, cv2.SIFT_create())

    showKeypoints(dahlia_example, kp_dahlia_example)
    showKeypoints(paradis_example, kp_paradis_example)
    showKeypoints(chardon_example, kp_chardon_example)

    categories, cats_dict = computeAllDescriptors(data_path)

    #-----------------------------------------------
    # Sauvegarde des descripteurs
    #-----------------------------------------------

    # save_path_dict = "./Vocabulary/sift_descriptors/sift_dico"
    # print("Sauvegarde des descripteurs dans", save_path_dict)

    # joblib.dump(cats_dict, save_path_dict)