import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

st.set_page_config(page_title="ECB", layout="wide")

st.title("📊 Dashboard Liquidité Eurosytem")

try:
    df = pd.read_csv("Data ECB.csv", sep=";")
    df.columns = df.columns.str.strip()
    
    # ---------------------------------------------------------
    # 🛠️ ZONE DE NETTOYAGE DES DONNÉES
    # ---------------------------------------------------------
    # On identifie la colonne de l'axe X (souvent la première, ex: la date)
    axe_x = df.columns[0]
    
    # Pour toutes les AUTRES colonnes, on force la conversion en nombres
    for col in df.columns:
        if col != axe_x:
            # errors='coerce' transforme tout ce qui n'est pas un nombre (texte, vide) en NaN (Not a Number)
            df[col] = pd.to_numeric(df[col], errors='coerce')
    
    # Optionnel : Si tu veux boucher les trous (ex: remplacer les valeurs nulles par la dernière valeur connue)
    # Décommente la ligne ci-dessous si tu veux éviter les "trous" dans ton graphique :
    # df = df.ffill() 
    # ---------------------------------------------------------

    st.sidebar.success("✅ Fichier chargé et converti en données numériques !")
    
    colonnes_disponibles = df.columns.tolist()
    axe_x_choisi = st.sidebar.selectbox("Choisir la colonne pour l'axe X", colonnes_disponibles, index=0)
    
    colonnes_numeriques = [col for col in colonnes_disponibles if col != axe_x_choisi]
    axes_y = st.sidebar.multiselect("Choisir les variables à afficher (Axe Y)", colonnes_numeriques, default=colonnes_numeriques[:1])

    if axes_y:
        # Plotly gère très bien les NaN : il laissera simplement un "vide" dans la courbe
        # au lieu de bloquer tout le graphique.
        fig = px.line(df, x=axe_x_choisi, y=axes_y, title="Évolution des données ECB")
        
        # Astuce pour que Plotly relie les points même s'il y a des valeurs nulles au milieu
        fig.update_traces(connectgaps=True)
        
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Veuillez sélectionner au moins une variable à afficher sur l'axe Y.")

    with st.expander("👀 Voir le détail des données (les valeurs vides affichent 'NaN')"):
        st.write(df)

except FileNotFoundError:
    st.error("❌ Le fichier 'Data ECB.csv' est introuvable.")