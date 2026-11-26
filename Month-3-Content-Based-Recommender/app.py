# Streamlit app for the Month 3 movie recommender
# run with:  streamlit run app.py

import os
import pickle

import streamlit as st

st.set_page_config(page_title="Movie Recommender", page_icon="🎬")


@st.cache_data
def load_data():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "similarity.pkl")
    with open(path, "rb") as f:
        return pickle.load(f)


data = load_data()
titles = data["titles"]
neighbor_indices = data["neighbor_indices"]
neighbor_scores = data["neighbor_scores"]


def recommend(title, n=5):
    idx = titles.index(title)
    result = []
    for i, score in zip(neighbor_indices[idx][:n], neighbor_scores[idx][:n]):
        result.append((titles[i], score))
    return result


st.title("Movie Recommendation System")
st.write("Pick a movie (you can type to search) and get 5 similar movies.")

selected = st.selectbox("Movie title", titles)

if st.button("Recommend"):
    st.subheader("Because you picked " + selected)
    for rank, (name, score) in enumerate(recommend(selected), start=1):
        st.write(f"{rank}. {name}  (similarity: {score:.2f})")
