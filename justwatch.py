import webbrowser
movies = movies = [
    "Tuhi Mera Sunday",
    "50/50",
    "Rhythm",
    "The Secret Life of Walter Mitty",
    "My Neighbor Totoro",
    "Jerry Maguire",
    "Moneyball",
    "Rocky",
    "School of Rock",
    "Almost Famous",
    "Begin Again",
    "The Terminal",
    "Cast Away",
    "Forrest Gump",
    "Big"
]

base_url = "https://www.justwatch.com/in/movie/"
for movie in movies:
    movie = movie.lower().replace(" ", "-").replace(".","-").replace(":","").replace("/","-").replace("_","-").replace(",","-")
    movie_url = base_url + movie
    try:
        webbrowser.open(movie_url)
        print(f"Opening: {movie_url}")
    except Exception :
        print(f"Failed to open {movie_url}: {Exception}")
    finally:
        print("Done")
