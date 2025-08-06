import requests

from bs4 import BeautifulSoup as bs

# open index html
with open('index.html','r') as file:
    soup = bs(file, 'html.parser')


# le titre de la page (<title> )
title = soup.title.string
print(title)

# le texte de la balise <h1> avec ID "titre"
h1_title = soup.find('h1').string
print(h1_title)

# liste des produits
produits = soup.find_all('li')

# Dictionnaire pour stocker les produits
produit_dict = {} # dictionnaire vide

for produit in produits:
    # le nom du produit
    nom = produit.find('h2').string
    
    # le prix du produit 
    prix_str = produit.find('p', class_='price').string

    # split le prix pour enlever le texte "Prix : "
    prix = prix_str.split(' ')
    prix = prix[1]  # on prend la deuxième partie après le split

    # la description du produit
    description = produit.find_all('p')[-1].string
    description = description.strip('Description :')  # enlever les espaces inutiles

    # on ajoute le produit au dictionnaire
    produit_dict[nom] = {
        'prix': prix,
        'description': description
    }

# Netoyage du dictionnaire
for nom in produit_dict.keys():
    prix_str = produit_dict[nom]['prix']
    # enlever le symbole euro et convertir en float
    prix = prix_str.strip('â‚¬')
    produit_dict[nom]['prix'] = f'{float(prix)*1.2}$' # conversion en dollars

# Affichage du dictionnaire des produits
print(produit_dict)


    



    
