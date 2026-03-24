import streamlit as st
import numpy as np
from matplotlib import pyplot as plt
from pandas import read_csv
import pandas as pd
import seaborn as sns
from pandas.plotting import scatter_matrix

st.sidebar.title(" Projet Beans & Pods ")
menu = st.sidebar.selectbox ("Navigation",
    ['Accueil', 'Les Donnees', 'Peek at the data', 'Statistiques', 'Correlation', 'Visualisation', 'Rapport']
)

st.markdown(
    """
    <div style='text-align:center'>

    <h1>
    Analyse des ventes Beans & Pods
    </h1>

    <p style='color:blue'>
    Application Streamlit pour une analyse general
    </p>

    </div>
    """,
    unsafe_allow_html=True
)

chemin = 'BeansDataSet.csv'
data = read_csv(chemin)

data['Total_Ventes'] = data[
    ['Robusta', 'Arabica', 'Espresso', 'Lungo', 'Latte', 'Cappuccino']
].sum(axis=1)

if menu == 'Accueil':
    st.header('Presentation du projet')
    st.write('mon  application permet d analyser les ventes de Beans & Pods.')
    st.write('Elle permet aussi d afficher les donnees,')
    st.write('de calculer des statistiques descriptives,')
    st.write('de visualiser les informations,')
    st.write('et je vais produire un rapport final.')

    st.subheader('Les 5 premieres lignes')
    st.write(data.head())

elif menu == 'Les Donnees':
    st.header('Affichage des donnees')
    st.dataframe(data)

elif menu == 'Peek at the data':
    st.header('Peek at the data')

    st.subheader('Les dimensions')
    st.write('Le nombre de lignes :', data.shape[0])
    st.write('Le nombre de colonnes :', data.shape[1])

    st.subheader('Les 5 premieres lignes')
    st.write(data.head())

    st.subheader('Les 5 dernieres lignes')
    st.write(data.tail())

    st.subheader('Les types de donnees')
    st.write(data.dtypes)

    st.subheader('Distribution du canal')
    st.write(data.groupby('Channel').size())

    figure, ax = plt.subplots()
    data['Channel'].value_counts().plot(kind='bar', ax=ax)
    ax.set_xlabel('Canal')
    ax.set_ylabel('Nombre de transactions')
    st.pyplot(figure)

    st.subheader('Distribution de la region')
    st.write(data.groupby('Region').size())

    figure, ax = plt.subplots()
    data['Region'].value_counts().plot(kind='bar', ax=ax)
    ax.set_xlabel('Region')
    ax.set_ylabel('Nombre de transactions')
    st.pyplot(figure)

elif menu == 'Statistiques':
    st.header('Statistiques descriptives')
    st.write(data.describe())

    st.subheader('La moyenne')
    st.write(data.mean(numeric_only=True))

    st.subheader('Somme des ventes par produit')
    total_produits = data[['Robusta', 'Arabica', 'Espresso', 'Lungo', 'Latte', 'Cappuccino']].sum()
    st.write(total_produits)

    figure, ax = plt.subplots()
    total_produits.plot(kind='bar', ax=ax)
    ax.set_xlabel('Produits')
    ax.set_ylabel('Total des ventes')
    st.pyplot(figure)

    st.subheader('Somme des ventes par canal')
    ventes_canal = data.groupby('Channel')['Total_Ventes'].sum()
    st.write(ventes_canal) 

    figure, ax = plt.subplots()
    ventes_canal.plot(kind='bar', ax=ax)
    ax.set_xlabel('Canal')
    ax.set_ylabel('Total des ventes')
    st.pyplot(figure)

    st.subheader('Somme des ventes par region')
    ventes_region = data.groupby('Region')['Total_Ventes'].sum()
    st.write(ventes_region)

    figure, ax = plt.subplots()
    ventes_region.plot(kind='bar', ax=ax)
    ax.set_xlabel('Region')
    ax.set_ylabel('Total des ventes')
    st.pyplot(figure)

elif menu == 'Correlation':
    st.header('Correlation entre les variables numeriques')
    figure, ax = plt.subplots(figsize=(12, 8))
    sns.heatmap(data.corr(numeric_only=True), annot=True, fmt='.2f', cmap='coolwarm', ax=ax)
    st.pyplot(figure)

elif menu == 'Visualisation':
    st.header('Techniques de visualisation')

    st.subheader('Histogramme des variables')
    data.hist(bins=20, figsize=(15, 10), grid=True)
    st.pyplot(plt.gcf())

    st.subheader('Boites a moustaches')
    data[['Robusta', 'Arabica', 'Espresso', 'Lungo', 'Latte', 'Cappuccino', 'Total_Ventes']].plot(
        kind='box', figsize=(15, 8),subplots=True, layout=(3, 3), sharex=False, sharey=False
    )
    st.pyplot(plt.gcf())

    st.subheader('Scatter matrice')
    scatter_matrix(
        data[['Robusta', 'Arabica', 'Espresso', 'Lungo', 'Latte', 'Cappuccino', 'Total_Ventes']],
        figsize=(18, 18)
    )
    st.pyplot(plt.gcf())

    st.subheader('Ventes totales par canal')
    figure, ax = plt.subplots()
    data.groupby('Channel')['Total_Ventes'].sum().plot(kind='bar', ax=ax)
    ax.set_xlabel('Canal')
    ax.set_ylabel('Total des ventes')
    st.pyplot(figure)

    st.subheader('Ventes totales par region')
    figure, ax = plt.subplots()
    data.groupby('Region')['Total_Ventes'].sum().plot(kind='bar', ax=ax)
    ax.set_xlabel('Region')
    ax.set_ylabel('Total des ventes')
    st.pyplot(figure)

    st.subheader('Valeurs aberrantes')
    df_num = data[['Robusta', 'Arabica', 'Espresso', 'Lungo', 'Latte', 'Cappuccino', 'Total_Ventes']]
    resultat = []

    for col in df_num.columns:
        Q1 = np.percentile(df_num[col], 25)
        Q2 = np.percentile(df_num[col], 50)
        Q3 = np.percentile(df_num[col], 75)
        IQR = Q3 - Q1
        born_inf = Q1 - 1.5 * IQR
        born_sup = Q3 + 1.5 * IQR
        nb_out_inf = np.sum(df_num[col] < born_inf)
        nb_out_sup = np.sum(df_num[col] > born_sup)
        nb_total = nb_out_inf + nb_out_sup

        resultat.append({
            'Colonne': col,
            'Q1': Q1,
            'Q2': Q2,
            'Q3': Q3,
            'Borne_inf': born_inf,
            'Borne_sup': born_sup,
            'Nb_out_inf': nb_out_inf,
            'Nb_out_sup': nb_out_sup,
            'Total': nb_total
        })

    resultat_df = pd.DataFrame(resultat)
    st.dataframe(resultat_df)

else:
    st.header("Rapport d'analyse et recommandations")

    st.subheader('Constats')
    st.write('- Le canal Store contient plus de transactions que Online.')
    st.write('- Le canal Online a une moyenne de ventes par transaction plus elevee.')
    st.write('- La region South domine le chiffre de ventes total.')
    st.write('- Robusta et Espresso sont les produits les plus vendus.')
    st.write('- Cappuccino est le produit le moins vendu.')

    st.subheader('Recommandations')
    st.write('- Investir plus de marketing dans la region South, car elle genere le plus de ventes.')
    st.write('- Renforcer la publicite du canal Online, car il rapporte plus par transaction.')
    st.write('- Mettre en avant Robusta et Espresso dans les promotions.')
    st.write('- Creer des offres combinees pour aider les ventes de Cappuccino, Latte et Lungo.')

    st.subheader('Donnees supplementaires a collecter')
    st.write('- Age des clients')
    st.write('- Sexe des clients')
    st.write('- Frequence d achat')
    st.write('- Date exacte des achats')
    st.write('- Prix unitaire et profit par produit')
    st.write('- Campagne marketing source')