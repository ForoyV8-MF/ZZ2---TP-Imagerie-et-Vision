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
# calcule l'histogramme d'une image en M niveaux de gris avec un nombre de bins (nbins) donné
def histo(I, nbins, M):
    h = np.zeros(nbins)
    #TODO Compléter
    for i in range(I.shape[0]):
        for j in range(I.shape[1]):
            m = (int) ((I[i,j]*nbins)/M)
            h[m-1] += 1
    # print(h)

    return h

################################################################
# Calcule l'image résultant d'un étirement d'histogramme
def etirehisto(I):
    Ie = np.zeros(I.shape)
    #TODO Compléter
    min , max  = 255 , 0
    G = 0

    for i in range(I.shape[0]):
        for j in range(I.shape[1]):
            G = (int) (I[i,j])
            if(G < min):
                min = G
            else:
                if(G > max):
                    max = G

    print(min, max)
    
    Ie = (256-1)*((I-min)/(max-min))

    return Ie.astype(np.uint8)

################################################################
def main():
    # Chargement d'une image
    if len(sys.argv) > 1:
        filename = "../images/"+sys.argv[1] #Récupère le nom du fichier s'il est donné en argument, exemple: python3 filtrage.py "nomdufichier"
    else:
        filename = "../images/moon.jpg" #Image par défaut
    img = cv2.imread(filename)

    # Conversion de l'image en niveaux de gris
    #imggray = rgb2gray(img)
    imggray=cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # nombre de niveaux de gris
    M = 256    
    # nombre de bins de l'histogrammes (par défaut : un bin par niveau de gris)
    nbins = 256

    # calcul de l'histogramme
    h = histo(imggray, nbins,M)
    # h = cv2.calcHist([img],[0],None,[nbins],[0,256])

    # Etirement d'histogramme (stretching)
    Is = etirehisto(imggray)
    hs = histo(Is, nbins,M)

    # Egalisation d'histogramme
    Ieg = cv2.equalizeHist(img)
    heg = histo(Ieg, nbins, M) 

    #affichage des histogrammes
    plt.subplot(321)
    plt.imshow(img, cmap="gray", vmin=0, vmax=M-1) 
    plt.title('Image niveaux de gris')

    plt.subplot(322) 
    plt.stem(np.arange(0, M, step=M/h.shape[0]),h, use_line_collection = True, markerfmt = 'r.', linefmt = 'g-')
    plt.ylabel('Fréquence')
    plt.title('Histogramme')
    plt.xticks(np.arange(0, M, step=10)) 

    plt.subplot(323)
    plt.imshow(Is, cmap="gray", vmin=0, vmax=M-1) 
    plt.title('Image étirée') 

    plt.subplot(324) 
    plt.stem(np.arange(0, M, step=M/hs.shape[0]),hs, use_line_collection = True, markerfmt = 'r.', linefmt = 'g-')
    plt.ylabel('Fréquence')
    plt.title('Histogramme étiré') 
    plt.xticks(np.arange(0, M, step=10))   

    plt.subplot(325)
    plt.imshow(Ieg, cmap="gray", vmin=0, vmax=M-1) 
    plt.title('Image égalisée') 

    plt.subplot(326) 
    plt.stem(np.arange(0, M, step=M/heg.shape[0]),heg, use_line_collection = True, markerfmt = 'r.', linefmt = 'g-')
    plt.ylabel('Fréquence')
    plt.title('Histogramme égalisé') 
    plt.xticks(np.arange(0, M, step=10)) 
       
    plt.show()


if __name__ == '__main__':
    main()




