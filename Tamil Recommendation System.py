movies = {
    "Enthiran": ["sci-fi", "action"],
    "2.0": ["sci-fi", "action"],
    "Indian": ["action", "thriller"],
    "Vikram": ["action", "thriller"],
    "Kaithi": ["action", "thriller"],
    "Master": ["action", "drama"],
    "Thunivu": ["action", "thriller"],
    "Minnale": ["romance", "drama"],
    "96": ["romance", "drama"],
    "Vinnaithaandi Varuvaayaa": ["romance", "drama"],
    "Sillunu Oru Kaadhal": ["romance", "drama"],
    "Alaipayuthey": ["romance", "drama"],
    "OK Kanmani": ["romance", "drama"],
    "Kadhal": ["romance", "drama"],
    "Ratsasan": ["thriller", "mystery"],
    "Psycho": ["thriller", "mystery"],
    "Pizza": ["thriller", "horror"],
    "Dhuruvangal Pathinaaru": ["thriller", "mystery"],
    "Eeram": ["thriller", "mystery"],
    "Boss Engira Bhaskaran": ["comedy", "family"],
    "Siva Manasula Sakthi": ["comedy", "romance"],
    "OK OK": ["comedy", "romance"],
    "Varuthapadatha Valibar Sangam": ["comedy", "family"],
    "Kalakalappu": ["comedy", "family"],
    "Ponniyin Selvan Part 1": ["historical", "epic"],
    "Ponniyin Selvan Part 2": ["historical", "epic"],
    "Baahubali": ["historical", "epic"],
    "Asuran": ["drama", "action"],
    "Pariyerum Perumal": ["drama", "social"]
}
def recommend(user_likes):
    recommendations = []
    
    for movie, genres in movies.items():
        for preference in user_likes:
            if preference in genres and movie not in recommendations:
                recommendations.append(movie)
    
    return recommendations
if __name__ == "__main__":
    print("Welcome to Tamil Movie Recommender!")
    print("We have an Vast Genres like Action,Romance,Drama,Thriller,Mystery,Sci-fi,Comedy,Family,Historical,Epic")
    prefs = input("Select your favorite genres:").lower().split(",")
    prefs = [p.strip() for p in prefs]
    
    result = recommend(prefs)
    
    if result:
        print("\nRecommended Movies for You:")
        for r in result:
            print("-", r)
    else:
        print("Sorry,No match for your Search!!.")
