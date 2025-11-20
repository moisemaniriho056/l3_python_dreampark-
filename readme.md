# DreamPark – Projet POO Python (L3)

Projet de programmation orientée objet en Python simulant un parking intelligent **DreamPark**.

Le projet est organisé en plusieurs classes (modèle métier), des tests unitaires et deux interfaces :
un **menu texte** et une **interface graphique Tkinter**.

---

## 1. Structure du projet

- `Implementation/`  
  Contient toutes les classes métier :
  - Parking, Place, Voiture  
  - Acces, Camera, Borne_ticket, Teleporteur, Panneau_affichage  
  - Client, Abonnement, Contrat  
  - Service, Livraison, Entretien, Maintenance  
  - Placement, Statistiques  

- `Test/`  
  Contient les tests unitaires associés aux classes principales  
  (ex. `VoitureTest.py`, `PlaceTest.py`, `ParkingTest.py`, `AccesTest.py`, etc.).

- `main.py`  
  Programme principal en mode **menu texte**.

- `dreampark_gui.py`  
  Interface graphique en **Tkinter**.

---

## 2. Prérequis

- Python 3.10+  
- Optionnel : environnement virtuel (`venv`)

---

## 3. Lancer le projet (menu texte)

Depuis la racine du projet :

```bash
python main.py
