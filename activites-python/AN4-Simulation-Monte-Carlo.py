import numpy as np
import matplotlib.pyplot as plt

#Renvoie une valeur aléatoire de la variable L[0] d'incertitude-type L[1]
def Alea(L) :
    tirage=np.random.normal() #Tirage entre -infini et +infini (loi normale)
    return L[0]+L[1]*tirage
#############################################################################
#Entrées à compléter de la manière suivante : [valeur, u(valeur)]
m=[à compléter,à compléter] # masse en g
V=[à compléter,à compléter] # volume en L
############################################################################
#Méthode de Monte Carlo pour trouver l'incertitude sur Rho (masse volumique)
Rho = []
iteration=100000
for i in range(iteration) :
    AleaRho=Alea(m)/Alea(V) # tirage aléatoire de Rho
    Rho.append(AleaRho)     # ajout de la valeur aléatoire à la liste

MoyRho=sum(Rho)/iteration   # moyenne des valeurs tirées aléatoirement
uRho=(1/(iteration-1)*sum((np.array(Rho)-MoyRho)**2.))**0.5 # incertitude
############################################################################
#Affichage
print('Masse volumique de l''eau Rho :', round(MoyRho,3))
print('Incertitude u(rho) :', round(uRho,3))
plt.hist(Rho,range =(997.0,1002.0),bins =50,color ='blue',edgecolor ='black')
plt.xlabel('Masse volumique de l''eau (en g/L)')
plt.ylabel('Effectif')
plt.title('Pour 100 000 iterations')
plt.show()
############################################################################
