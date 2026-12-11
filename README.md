# MOVIE RECOMMENDATION SYSTEM - A20
Dataset: TMDB 5000 Movies (Kaggle) - Yaha same format ka 20 movies sample use kiya
Task 1: Load & Understand - Shape (20,2), Columns title, overview
Task 2: Preprocessing - clean_text: lowercase, special char remove, stopwords remove
Task 3: TF-IDF - Matrix (20,169), max_features=5000, ngram (1,2)
Task 4: Cosine Similarity - Matrix (20,20), Angle dekhta hai, Length nahi
Task 5: recommend() - Top-5, Test: Avengers->Thor, Interstellar->Inception, Dangal->Bahubali
Task 6: Streamlit App - app.py, selectbox + Recommend button
Task 7: requirements.txt - streamlit, pandas, sklearn, numpy, nltk
Task 8: GitHub Repo - Link niche daalo
Task 9: Render Deploy - Link niche daalo
Run Local: pip install -r requirements.txt, streamlit run app.py
Files: A20-Notebook.ipynb + app.py + movies.pkl + similarity.pkl + requirements.txt
