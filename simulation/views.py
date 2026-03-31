from django.shortcuts import render
from django.http import JsonResponse
import random
from .models import Feu

etat_actuel = "fluide"

def prochain_etat_markov(etat):
    # Matrice de transition (Markov)
    # Probabilités de [Fluide, Ralenti, Bouchon]
    transitions = {
        "fluide": {"fluide": 0.7, "ralenti": 0.2, "bouchon": 0.1},
        "ralenti": {"fluide": 0.3, "ralenti": 0.4, "bouchon": 0.3},
        "bouchon": {"fluide": 0.1, "ralenti": 0.6, "bouchon": 0.3}
    }
    
    choix = random.random()
    cumul = 0
    for nouvel_etat, proba in transitions[etat].items():
        cumul += proba
        if choix <= cumul:
            return nouvel_etat
    return etat

def home(request):
    return render(request, 'home.html')

def etat_traffic(request):
    global etat_actuel
    
    # Évolution de la chaîne de Markov (toutes les X secondes via l'IHM)
    etat_actuel = prochain_etat_markov(etat_actuel)
    
    # Modèle de Monte Carlo pour la génération (Probabilité d'arrivée de 60%)
    nouveau_vehicule = random.random() < 0.60
    
    # Vitesse de base selon l'état
    vitesses = {"fluide": 4, "ralenti": 2, "bouchon": 1}

    # Liste des feux
    feux = list(Feu.objects.values('id', 'nom', 'etat'))

    return JsonResponse({
        "etat": etat_actuel,
        "vitesse_globale": vitesses[etat_actuel],
        "nouveau_vehicule": nouveau_vehicule,
        "feux": feux
    })


