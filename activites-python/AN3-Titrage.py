import numpy as np
import matplotlib.pyplot as plt
# créer ici la variable Ca et saisir sa valeur en mol/L
# créer ici la variable Va et saisir sa valeur en mL
# créer ici la variable Vburette et saisir sa valeur en mL
# créer ici la variable Cb et saisir sa valeur en mol/L

Vb=[]   # liste du volume de base
naf=[]  # liste de la quantité de matière finale d’acide
nbf=[]  # liste de la quantité de matière finale de base

Vbe = … # remplacer les pointillés, question B.4

for i in range(0,Vburette+1) :
	Vb.append(i+1) #on verse mL par mL

	if Vb[i]<Vbe :
		nbf.append(0)
		naf.append(Ca*Va/1000-Cb*Vb[i]/1000)

	else :
		nbf.append(Cb*Vb[i]/1000-Ca*Va/1000)
		naf.append(0)

plt.title("Quantités de matière en fonction du volume de solution titrante")
plt.xlabel("Volume de solution titrante versé (en mL)")
plt.ylabel("Quantités de matière (en mol)")
plt.grid(True)
plt.plot(Vb,naf,c='red',label='acide dans le bécher')
plt.plot(Vb,nbf,c='green',label='base dans le bécher')
plt.legend()
plt.show()
