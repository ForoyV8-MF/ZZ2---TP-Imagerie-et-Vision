# -*-coding:UTF8 -*
#-------------------------------
# script du TD1
# Traitement par histogramme
#-------------------------------

import cv2
from matplotlib import pyplot as plt
import numpy as np
import sys

################################################################
# Conversion en niveaux de gris sur 1 seul canal
def rgb2gray(rgb):
    return np.dot(rgb[...,:3], [0.2989, 0.5870, 0.1140])

################################################################
# Calcule l'histogramme d'une image en M niveaux de gris avec un nombre de bins (nbins) donné
def histo(I, nbins, M):

    h = np.zeros(nbins)

    #TODO Compléter
    for i in range(I.shape[0]):
        for j in range(I.shape[1]):
            m = min(nbins - 1, ((I[i,j] * nbins) // M))
            h[m] += 1

    return h

################################################################
# Calcule l'image résultant d'un étirement d'histogramme
def etirehisto(I, nbins):

    Ie = np.zeros(I.shape)

    #TODO Compléter
    min_out , max_out = 0 , 255
    min_I, max_I = I[0, 0] , I[0, 0]

    for i in range(I.shape[0]):
        for j in range(I.shape[1]):
            if(I[i, j] < min_I):
                min_I = I[i, j]
            else:
                if(I[i, j] > max_I):
                    max_I = I[i, j]

    print("Mnimum et Maximum : ", min_I, max_I)

    a = (max_out - min_out) / (max_I - min_I) # Facteur d'échelle
    b = min_out - a * min_I # Décalage OFFSET

    # Transformation Linéaire
    Ie = a * I + b

    return Ie.astype(np.uint8)

################################################################
def main():

    # Chargement d'une image
    if len(sys.argv) > 1:
        filename = "../images/" + sys.argv[1] # Récupère le nom du fichier s'il est donné en argument, exemple: python3 filtrage.py "nomdufichier"
    else:
        filename = "../images/mount.jpg" # Image par défaut
    img = cv2.imread(filename)

    # Conversion de l'image en niveaux de gris. imggray = rgb2gray(img)
    imggray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Nombre de niveaux de gris
    M = 256
    # Nombre de bins de l'histogramme (par défaut : un bin par niveau de gris)
    nbins = 256

    # Calcul des histogrammes
    h1 = histo(imggray, nbins, M)
    h2 = cv2.calcHist([imggray], [0], None, [nbins], [0,256])

    # Etirement d'histogramme (stretching)
    Is = etirehisto(imggray, nbins)
    hs = histo(Is, nbins, M)

    # Egalisation d'histogramme
    Ieg = cv2.equalizeHist(imggray)
    heg = histo(Ieg, nbins, M)

################################################################

    # Affichage de l'image
    # plt.subplot(321)
    # plt.imshow(img, cmap = "gray", vmin = 0, vmax = M-1) 
    # plt.title('Image')

    # Affichage de l'image en niveaux de gris
    plt.subplot(321)
    plt.imshow(img, cmap = "gray", vmin = 0, vmax = M-1) 
    plt.title('Image en niveaux de gris')

    # Affichage de l'histogramme personnel
    plt.subplot(322)
    x = np.arange(0, M, step = M / h1.shape[0])
    y = h1
    use_line_collection = True # Ancien argument optionnel de plt.stem()
    plt.stem(x, y, markerfmt = 'r.', linefmt = 'g-')
    plt.ylabel('Fréquence')
    plt.title('Histogramme (Non OPENCV2)')
    plt.xticks(np.arange(0, M, step = 10)) 

    # Affichage de l'histogramme CV2
    # plt.subplot(324)
    # x = np.arange(0, M, step = M / h2.shape[0])
    # y = h2
    # use_line_collection = True # Ancien argument optionnel de plt.stem()
    # plt.stem(x, y, markerfmt = 'r.', linefmt = 'g-')
    # plt.ylabel('Fréquence')
    # plt.title('Histogramme CV2')
    # plt.xticks(np.arange(0, M, step = 10)) 

    # Affichage de l'image étirée
    plt.subplot(323)
    plt.imshow(Is, cmap = "gray", vmin = 0, vmax = M-1) 
    plt.title('Image étirée')

    # Affichage de l'histogramme étiré
    plt.subplot(324)
    x = np.arange(0, M, step = M / hs.shape[0])
    y = hs
    use_line_collection = True # Ancien argument optionnel de plt.stem()
    plt.stem(x, y, markerfmt = 'r.', linefmt = 'g-')
    plt.ylabel('Fréquence')
    plt.title('Histogramme de l\'image étirée') 
    plt.xticks(np.arange(0, M, step=10))   

    # Affichage de l'image égalisée
    plt.subplot(325)
    plt.imshow(Ieg, cmap = "gray", vmin = 0, vmax = M-1) 
    plt.title('Image égalisée') 

    # Affichage de l'histogramme égalisée
    plt.subplot(326)
    x = np.arange(0, M, step = M / heg.shape[0])
    y = heg
    use_line_collection = True # Ancien argument optionnel de plt.stem()
    plt.stem(x , y, markerfmt = 'r.', linefmt = 'g-')
    plt.ylabel('Fréquence')
    plt.title('Histogramme de l\'image égalisée') 
    plt.xticks(np.arange(0, M, step=10)) 
       
    plt.show()


if __name__ == '__main__':
    main()
