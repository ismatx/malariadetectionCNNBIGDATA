import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# 1. Configuration de la page
st.set_page_config(page_title="Détection Malaria", page_icon="🦟")
st.title("🔬 Détection de la Malaria")
st.write("Téléchargez une image de cellule pour détecter si elle est parasitée ou non.")

# 2. Chargement du modèle (avec cache pour la rapidité)
@st.cache_resource
def load_model():
    # Assure-toi que le fichier .h5 est dans le même dossier
    model = tf.keras.models.load_model('malaria_prediction.h5')
    return model

try:
    model = load_model()
except Exception as e:
    st.error(f"Erreur lors du chargement du modèle : {e}")
    st.stop()

# 3. Définition des classes (Basé sur l'ordre alphabétique standard : Parasitized, Uninfected)
class_names = ['Parasitized', 'Uninfected']

# 4. Interface de téléchargement
uploaded_file = st.file_uploader("Choisissez une image...", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    # Afficher l'image
    image = Image.open(uploaded_file)
    st.image(image, caption='Image téléchargée', use_column_width=True)
    
    st.write("Analyse en cours...")
    
    # 5. Prétraitement (Le modèle inclut déjà le redimensionnement, mais on doit convertir en array)
    img_array = tf.keras.preprocessing.image.img_to_array(image)
    img_array = tf.expand_dims(img_array, 0)  # Créer un batch (1, height, width, 3)

    # 6. Prédiction
    prediction = model.predict(img_array)
    score = prediction[0][0]

    # Logique basée sur ton notebook
    # 0 = Parasitized, 1 = Uninfected (Ordre alphabétique des dossiers)
    if score > 0.5:
        predicted_class = class_names[1] # Uninfected
        confidence = (score - 0.5) * 2 * 100
        color = "green"
    else:
        predicted_class = class_names[0] # Parasitized
        confidence = (0.5 - score) * 2 * 100
        color = "red"

    # 7. Affichage du résultat
    st.markdown(f"### Résultat : <span style='color:{color}'>{predicted_class}</span>", unsafe_allow_html=True)
    st.write(f"Confiance : **{confidence:.2f}%**")
    
    # Barre de progression visuelle
    if predicted_class == 'Parasitized':
        st.progress(int(confidence), text="Probabilité d'infection")
    else:
        st.balloons()
        st.success("Cellule saine détectée !")