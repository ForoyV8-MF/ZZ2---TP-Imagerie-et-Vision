#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Aug  6 08:46:29 2018
@author: thierrychateau Céline Teulière
"""
import cv2
from matplotlib import pyplot as plt
import numpy as np


###############################################################
# Fonctions de calcul de matrice de transformation homogènes
def roty(t):
    Ry=np.array([(np.cos(t) ,0 ,np.sin(t) ,0),\
                 (0 ,1 ,0 ,0),\
                 (-np.sin(t) ,0 ,np.cos(t) ,0),\
                 (0 ,0 ,0 ,1)])
    return Ry
def rotx(t):
    Rx=np.array([(1 ,0 ,0 ,0),\
                 (0, np.cos(t)  ,-np.sin(t)  ,0),\
                 (0, np.sin(t), np.cos(t), 0),\
                 (0, 0, 0, 1)])
    return Rx
def rotz(t):
    Rz=np.array([(np.cos(t), -np.sin(t), 0, 0),\
                 (np.sin(t),  np.cos(t), 0, 0),\
                 (0, 0, 1, 0),\
                 (0, 0, 0, 1)])
    return Rz
def trans(x,y,z):
    T=np.array([(1, 0, 0, x),\
                (0, 1, 0, y),\
                (0, 0, 1, z),\
                (0, 0, 0, 1)])
    return T

# Conversion Deg./Rad.
def DR(d):
    return (d*np.pi/180)

# Fonction de projection d'un point 3D P dans la caméra de matrice de projection C
# (P en coordonnées cartésiennes)
def proj(C,P):
    P = np.append(P,1)
    p = C @ P
    pc = np.array([p[0]/p[2],p[1]/p[2]])
    return (pc)

################################################################
# Fonction exécutée quand le fichier est lancé comme un script
#
def main():
    # charger les images cam1 (gauche) et cam2 (droite) 
    il = cv2.imread("cam1.png",0) #, 0 to load as grayscale image
    ir = cv2.imread("cam2.png",0)
    # Paramètres intrinsèques (sans distorsion)
    u0 = 800
    v0 = 600
    f = 1750 # focale en pixels (fx = fy)

    # Matrice intrinsèque :
    # TO BE COMPLETED
    
    Mi = np.array( [(f,0,u0,0),
                   (0,f,v0,0),
                   (u0, v0, 1,0)])

    # Matrices extrinsèques

    # TO BE COMPLETED

    Mel = roty(-20)@rotx(160)@trans(2,0,5)
    Mer = roty(20)@rotx(160)@trans(-2,0,-5)

    # Modèle de projection des caméras
    # Note : produit matriciel en python : @

    Cl = Mi @ Mel # (roty(DR(20)) @ trans(-1,1,0))
    Cr = Mi @ Mer # (roty(DR(-20)) @ trans(-1,-1,0))

    print("Cl = ",Cl)
    print("Cr = ",Cr)

    # projeter un coin du cube corner dans les images
    # TO BE COMPLETED
    P1 = np.array([-0.5,0.5,0.5]) # coordonnées cartésiennes
    pl = proj(Cl,P1)
    pr = proj(Cr,P1)

    # Affichage
    plt.subplot(121)
    plt.imshow(il,'gray')
    plt.title('Image caméra gauche')
    plt.plot(pl[0],pl[1],'og')
    plt.subplot(122)
    plt.imshow(ir,'gray')
    plt.title('Image caméra droite')
    plt.plot(pr[0],pr[1],'og')
    plt.show()
    
if __name__ == "__main__":
    main()
