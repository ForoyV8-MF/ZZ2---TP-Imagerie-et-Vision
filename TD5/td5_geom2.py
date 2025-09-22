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
# Calcul des coordonnées 3D  d'un point projeté dans 2 caméras.
#
def triangulate(C1,C2,p1,p2):
    # Construction du système linéaire AX=B
    # TO BE COMPLETED
    #image 1
    A1 = np.array([C1[0,0]-C1[2,0]*p1, C1[0,1]-C1[2,1]*p1, C1[2,0]-C1[2,2]*p1])
    A2 = ...
    #image 2
    A3 =
    A4 = 
    A = np.array([A1,A2,A3,A4])

    # Line 1 of matrix B
    # TO BE COMPLETED
    B1 = np.array(...)
    B = np.array([B1,B2,B3,B4])
    print("A = ",A)
    # TO BE COMPLETED 
    # TIPS: pseudo-inverse d'une matrice X : np.linalg.pinv(X) 
    P = ...
    return P

# Affiche du texte dans une figure
def tellme(s):
    print(s)
    plt.title(s)#, fontsize=16)
    plt.draw()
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
    Mi = np.array([(f,0,u0,0),\
                   (0,f,v0,0),\
                   (0,0,1,0)])
    # Matrices extrinsèques
    Mel = roty(DR(-20)) @ rotx(DR(180)) @ trans(2,0,-5)
    Mer = roty(DR(20)) @ rotx(DR(180)) @ trans(-2,0,-5)
    # Modèle de projection des caméras
    # Note : produit matriciel en python : @
    Cl = Mi @ Mel
    Cr = Mi @ Mer
    print("Cl = ",Cl)
    print("Cr = ",Cr)
    # Affichage
    plt.subplot(121)
    plt.imshow(il,'gray')
    plt.title('Image caméra gauche')
    plt.subplot(122)
    plt.imshow(ir,'gray')
    plt.title('Image caméra droite')

     # Cliquez sur un point dans chaque caméra
    plt.subplot(121)
    tellme('Cliquez sur un point de l"image gauche')
    pl=plt.ginput()
    tellme('Image gauche')

    pl = np.asarray(pl[0])
    plt.subplot(122)
    tellme('Cliquez sur un point de l"image droite')
    pr=plt.ginput()
    tellme('Image droite')
    pr = np.asarray(pr[0])
    print(pr)

    # triangulation
    X = triangulate(Cl,Cr,pl,pr)
    print("P3d = ",X)
    plt.show()
    
if __name__ == "__main__":
    main()
