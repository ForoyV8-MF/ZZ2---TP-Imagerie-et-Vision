# -*-coding:UTF8 -*
#-------------------------
# script du TD1
# Traitement couleur
#-------------------------

import cv2
from matplotlib import pyplot as plt
import numpy as np

################################################################
# calcule l'histogramme d'une image avec un nombre de bins donné
def calculhisto(I, nbins, M = 256):
    h = np.zeros(nbins)
    #TODO Compléter (voir exo1)
    h = np.zeros(nbins)

    for i in range(I.shape[0]):
        for j in range(I.shape[1]):
            m = (int) ((I[i,j]*nbins)/M)
            h[m-1] += 1

    # print(h)

    return h

################################################################
# Fonction principale
def main():
	# Chargement de l'image
	img = cv2.imread('../images/billard_large.jpg')
	# Conversion en RGB
	imgrgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
	
	# Conversion en HSV
	imghsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV) # ... à compléter
	# Extraction des canaux H, S, V ... à compléter 
	imgh = imghsv[:,:,0]
	imgs = imghsv[:,:,1]
	imgv = imghsv[:,:,2]

	# Calcul de l'histogramme de la teinte
	h = calculhisto(imgh,256)

	# Calculer la teinte correspondant au maximum de l'histogramme
	maxteinte = np.argmax(h) # ... à compléter

	# Construire le masque
	ep = 12 # tolérance
	mask = (imgh<maxteinte - ep) & (imgh>maxteinte + ep)# ... à compléter

	# Changer la teinte du vert vers le bleu
	nh = 120 #... à compléter # nouvelle teinte
	hnew = imgh*(1-mask) + (nh)*mask
	imghsv[:,:,0]=hnew

	# Conversion vers RGB image
	imgrgbnew = cv2.cvtColor(img, cv2.COLOR_BGR2RGB) # ... à compléter
	#imgrgbnew = #... à compléter

	# Affichage 
	plt.subplot(321),plt.imshow(imgrgb,vmin=0, vmax=255),plt.title('Image couleur')
	# ... à compléter
	plt.subplot(321),plt.imshow(imgh,vmin=0, vmax=255),plt.title('Image couleur')
	plt.subplot(322),plt.imshow(imgs,vmin=0, vmax=255),plt.title('Image couleur')
	plt.subplot(323),plt.imshow(imgv,vmin=0, vmax=255),plt.title('Image couleur')
	plt.subplot(324),plt.imshow(imgrgbnew,vmin=0, vmax=255),plt.title('Image couleur')

	# ...
	plt.show()

if __name__ == "__main__":
    main()
