# 🦟 Détection de la Malaria par Deep Learning

Ce projet est une application web interactive basée sur l'intelligence artificielle capable de détecter la présence de parasites de la malaria dans des images de cellules sanguines.

L'application utilise un **Réseau de Neurones Convolutif (CNN)** entraîné avec TensorFlow/Keras et est déployée via **Streamlit**.


##  Fonctionnalités
* **Upload d'image** : L'utilisateur peut charger une image microscopique (JPG, PNG).
* **Analyse instantanée** : Le modèle prédit si la cellule est "Parasitized" (Infectée) ou "Uninfected" (Saine).
* **Score de confiance** : Affiche la probabilité de la prédiction.
* **Interface intuitive** : Interface utilisateur simple et rapide.

##  Stack Technique
* **Python 3.9+**
* **TensorFlow / Keras** : Pour la construction et l'entraînement du modèle.
* **Streamlit** : Pour l'interface web (Frontend).
* **NumPy & Pillow** : Pour le traitement des images.

