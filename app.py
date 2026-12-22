import streamlit as st

st.set_page_config(
    page_title="Movie Finder",
    page_icon="🎬",
    layout="wide"
)

<<<<<<< HEAD
st.title("🎬 кино тайм 14587")
=======
st.title("🎬 кино тайм саламаликкум")
>>>>>>> c08baced6e7b9d2012c8d5651ce986911a95f891
st.write("Фильмдер әлеміне қош келдіңіз!")

search = st.text_input("Фильм атауын іздеу")

genre = st.selectbox(
    "Жанрды таңдаңыз",
    ["Барлығы", "Комедия", "Фантастика", "Драма", "Ужас"]
)

movies = [
    {"name": "Interstellar", "genre": "колик", "rating": 8.7},
    {"name": "Titanic", "genre": "Драма", "rating": 7.9},
    {"name": "Home Alone", "genre": "Комедия", "rating": 7.7},
    {"name": "The Conjuring", "genre": "Ужас", "rating": 7.5}
]

for movie in movies:
    if search.lower() in movie["name"].lower():
        if genre == "Барлығы" or genre == movie["genre"]:
            st.subheader(movie["name"])
            st.write("Жанр:", movie["genre"])
            st.write("⭐ Рейтинг:", movie["rating"])
            st.divider()
