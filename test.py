import pandas as pd
import plotly.express as px
import plotly.io as pio
import webbrowser
import os

# 1. Préparation des données
data = {
    'Jour': [1, 2, 3, 4, 5, 6, 7],
    'Prix': [100.2, 101.5, 100.8, 102.3, 103.1, 102.8, 104.5]
}
df = pd.DataFrame(data)

# 2. Création du graphique interactif
fig = px.line(df, x='Jour', y='Prix', title='Évolution de la Valeur de Marché (Portfolio)')
fig.update_traces(line_color='#004a99')

# 3. Conversion du graphique en HTML
graph_html = pio.to_html(fig, full_html=False, include_plotlyjs='cdn')

# 4. Construction de la page HTML (Note les triples guillemets f""" )
html_page = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Naboo - Treasury Dashboard</title>
    <style>
        body {{ font-family: sans-serif; margin: 40px; background-color: #f8f9fa; }}
        .header {{ color: #333; border-bottom: 2px solid #004a99; padding-bottom: 10px; }}
        .card {{ background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
    </style>
</head>
<body>
    <div class="header">
        <h1>Dashboard Trésorerie - Hello World</h1>
        <p>Analyse de la performance du portefeuille de réserves.</p>
    </div>
    <br>
    <div class="card">
        {graph_html}
    </div>
</body>
</html>
"""

# 5. Sauvegarde et ouverture
nom_fichier = "dashboard_report.html"
with open(nom_fichier, "w", encoding="utf-8") as f:
    f.write(html_page)

# Ouverture automatique du navigateur
webbrowser.open('file://' + os.path.realpath(nom_fichier))