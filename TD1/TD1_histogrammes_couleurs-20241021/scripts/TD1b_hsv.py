# -*-coding:UTF8 -*
#-------------------------
# script du TD1
# Traitement couleur
#-------------------------

import cv2
from matplotlib import pyplot as plt
import numpy as np

################################################################
# Calcule l'histogramme d'une image en M niveaux de gris avec un nombre de bins (nbins) donné
def calculhisto(I, nbins, M):

    h = np.zeros(nbins)

    #TODO Compléter
    for i in range(I.shape[0]):
        for j in range(I.shape[1]):
            m = min(nbins - 1, ((I[i,j] * nbins) // M))
            h[m] += 1

    return h

################################################################
# Fonction principale
def main():
     
	# Nombre de niveaux de gris
	M = 180 # On ne s'intéresse qu'aux valeurs H de HSV [0, 179]
	# Nombre de bins de l'histogramme (par défaut : un bin par niveau de gris)
	nbins = 256

	#1 Chargement de l'image
	filename = '../images/billard_large.jpg'
	img = cv2.imread(filename)

	#1 Conversion en HSV
	imghsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV) #TODO Compléter

	#2 Extraction des canaux H, S, V ... à compléter 
	imgh = imghsv[:,:,0]
	imgs = imghsv[:,:,1]
	imgv = imghsv[:,:,2]

	#2 Calcul de l'histogramme de la teinte (Hue : Teinte, S : Saturation, V : Value of lengthwave)
	h = calculhisto(imgh, nbins, M)

	#3 Calculer la teinte correspondant au maximum de l'histogramme
	maxteinte = np.argmax(h) #TODO Compléter
	# Normalement autour de 60 pour le vert en HSV, 120°
	print("Teinte Maximale : ", maxteinte)
    # Là c'est plutôt 88

	#4 Construit le masque, cela sélectionne les pixels où imgh est dans l'intervalle [maxteinte - ep, maxteinte + ep]
	ep = 3 # Tolérance. Plus la valeur est élevée, plus la plage de de teintes seront concernées.
	mask = (imgh < maxteinte - ep) | (imgh > maxteinte + ep) #TODO Compléter

	#5 Changer la teinte du vert vers le bleu
	#TODO Compléter
	nh = 120 # nouvelle teinte, bleue, 240°
    
    # (1 - mask) : Inversion des booléens pour mettre des 0 à la place du vert
	# * : Produit Matriciel, application des changements
    # nh * mask : on met 120 à tout les TRUE
    # Donc on fout tous les pixels verts à 0 et on leur ajoute 120 pur bleu.
	hnew = imgh * (1 - mask) + nh * mask
	imghsv[:,:,0] = hnew

	#6 Conversion vers RGB image
	imgrgbnew = cv2.cvtColor(imghsv, cv2.COLOR_HSV2RGB) #TODO Compléter

	#7 Affichage 
	plt.subplot(321), plt.imshow(img, vmin=0, vmax=255),plt.title('Image HSV')
	plt.subplot(322), plt.imshow(imgh, vmin=0, vmax=255),plt.title('Image canal 0')
	plt.subplot(323), plt.imshow(imgs, vmin=0, vmax=255),plt.title('Image canal 1')
	plt.subplot(324), plt.imshow(imgv, vmin=0, vmax=255),plt.title('Image canal 2')

	plt.subplot(325)
	x, y = np.arange(0, M, step = M / h.shape[0]), h
	use_line_collection = True # Ancien argument optionnel de plt.stem()
	plt.stem(x, y, markerfmt = 'r.', linefmt = 'g-')
	plt.ylabel('Fréquence')
	plt.title('Histogramme (OPENCV2)')
	plt.xticks(np.arange(0, M, step = 10))

	plt.subplot(326), plt.imshow(imgrgbnew, vmin=0, vmax=255), plt.title('Image modifiée')

	plt.show()

if __name__ == "__main__":
	main()
