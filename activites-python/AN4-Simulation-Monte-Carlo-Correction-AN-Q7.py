import numpy as np
import matplotlib.pyplot as plt

#Renvoie une valeur aléatoire de la variable L[0] d'incertitude-type L[1]
def Alea(L) :
    tirage=np.random.normal() #Tirage entre -infini et +infini (loi normale)
    return L[0]+L[1]*tirage
#############################################################################
#Entrées à compléter de la manière suivante : [valeur, u(valeur)]
m=[5.6, 0.5] # masse en g
V=[50.00, 0.02] # volume en L
############################################################################
#Méthode de Monte Carlo pour trouver l'incertitude sur Rho (masse volumique)
Conc = []
iteration=1000000
for i in range(iteration) :
    AleaConc=Alea(m)/Alea(V) # tirage aléatoire de Rho
    Conc.append(AleaConc)     # ajout de la valeur aléatoire à la liste

MoyConc=sum(Conc)/iteration   # moyenne des valeurs tirées aléatoirement
uConc=(1/(iteration-1)*sum((np.array(Conc)-MoyConc)**2.))**0.5 # incertitude
############################################################################
#Affichage
print('Concentration en masse Cm :', round(MoyConc,3))
print('Incertitude u(Cm) :', round(uConc,3))
plt.hist(Conc,range =(0.050,0.180),bins =50,color ='blue',edgecolor ='black')
plt.xlabel('Cm (en g/L)')
plt.ylabel('Effectif')
plt.title('Pour 1 000 000 iterations')
plt.show()
############################################################################



