import streamlit as st
import pickle




def Search(option):
    movie_index = movies[movies['title'] == option].index[0]
    distance = similarity[movie_index]
    movie_list = sorted(list(enumerate(distance)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movie = []
    for i in movie_list:
        recommended_movie.append(movies['title'][i[0]])
    return recommended_movie

similarity =pickle.load(open('similarity.pkl','rb'))
st.title("Movie Recommendation System")

movies=pickle.load(open('movies.pkl','rb'))


option = st.selectbox("Search movies",movies['title'].values)

if st.button("Search"):
    recommendation = Search(option)
    for i in recommendation:
     st.write(i)
