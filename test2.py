import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Naboo Treasury", layout="wide")

st.title("📊 Dashboard de Trésorerie")

# Création des données
data = {'Jour': [1, 2, 3, 4, 5], 'Prix': [100, 102, 101, 103, 105]}
df = pd.DataFrame(data)

# Sidebar pour les filtres
seuil = st.sidebar.slider("Filtrer par prix minimum", 100, 110, 100)
df_filtre = df[df['Prix'] >= seuil]

# Affichage du graphique
fig = px.line(df_filtre, x='Jour', y='Prix', title="Performance du Portefeuille")
st.plotly_chart(fig, use_container_width=True)

# Affichage du tableau de données
st.write("Détail des données :", df_filtre)