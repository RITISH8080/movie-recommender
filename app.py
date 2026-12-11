
import streamlit as st, pickle, pandas as pd
st.set_page_config(page_title="Movie Recommender", page_icon="🎬")
st.title("🎬 Movie Recommendation System")
st.write("TF-IDF + Cosine Similarity se banaya gaya - By Ritish Meshram")
movies = pickle.load(open("movies.pkl","rb"))
similarity = pickle.load(open("similarity.pkl","rb"))
selected = st.selectbox("Ek Movie Select Karo:", movies["title"].values)
if st.button("Recommend"):
    idx = movies[movies["title"]==selected].index[0]
    scores = sorted(list(enumerate(similarity[idx])), key=lambda x: x[1], reverse=True)[1:6]
    st.subheader("Tumhe Ye Pasand Aa Sakti Hai:")
    for i, s in scores:
        st.write(f"🎬 **{movies.iloc[i]['title']}** - Similarity: {round(float(s),3)}")
        st.write(f"   _{movies.iloc[i]['overview']}_")
st.caption("Task 6-7: Streamlit UI + Recommendations | Task 9: Deployed on Render")
