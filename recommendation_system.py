# Sistema de recomendaciones de películas con IA
# Usa similitud de características para recomendar películas

import json

# Base de datos de películas
movies = {
    1: {"title": "The Matrix", "genre": "Sci-Fi", "year": 1999, "rating": 8.7},
    2: {"title": "Inception", "genre": "Sci-Fi", "year": 2010, "rating": 8.8},
    3: {"title": "The Dark Knight", "genre": "Action", "year": 2008, "rating": 9.0},
    4: {"title": "Interstellar", "genre": "Sci-Fi", "year": 2014, "rating": 8.6},
    5: {"title": "Pulp Fiction", "genre": "Crime", "year": 1994, "rating": 8.9},
    6: {"title": "Forrest Gump", "genre": "Drama", "year": 1994, "rating": 8.8},
    7: {"title": "The Godfather", "genre": "Crime", "year": 1972, "rating": 9.2},
    8: {"title": "Tenet", "genre": "Sci-Fi", "year": 2020, "rating": 7.3},
    9: {"title": "Top Gun", "genre": "Action", "year": 1986, "rating": 7.2},
    10: {"title": "Oppenheimer", "genre": "Drama", "year": 2023, "rating": 8.5},
}

# Función para obtener recomendaciones
def get_recommendations(user_genre, min_rating=7.0):
    """
    Recomienda películas basándose en género y rating mínimo
    
    Args:
        user_genre: Género que busca el usuario
        min_rating: Rating mínimo (default 7.0)
    
    Returns:
        Lista de películas recomendadas
    """
    recommendations = []
    
    for movie_id, movie in movies.items():
        if movie["genre"].lower() == user_genre.lower() and movie["rating"] >= min_rating:
            recommendations.append({
                "id": movie_id,
                "title": movie["title"],
                "year": movie["year"],
                "rating": movie["rating"]
            })
    
    # Ordenar por rating (mejor primero)
    recommendations.sort(key=lambda x: x["rating"], reverse=True)
    return recommendations

# Función para mostrar todas las películas
def show_all_movies():
    """Muestra todas las películas disponibles"""
    print("\n" + "="*60)
    print("PELÍCULAS DISPONIBLES")
    print("="*60)
    
    for movie_id, movie in movies.items():
        print(f"{movie_id}. {movie['title']:<25} | {movie['genre']:<10} | {movie['year']} | ⭐ {movie['rating']}")
    print("="*60 + "\n")

# Función principal
def main():
    """Ejecuta el sistema de recomendaciones"""
    print("\n")
    print("╔" + "="*58 + "╗")
    print("║" + " "*15 + "SISTEMA DE RECOMENDACIONES DE PELÍCULAS" + " "*5 + "║")
    print("╚" + "="*58 + "╝")
    
    # Mostrar películas disponibles
    show_all_movies()
    
    # Ejemplo 1: Películas de Sci-Fi con rating > 8.0
    print("BÚSQUEDA 1: Películas de Ciencia Ficción con rating > 8.0")
    print("-" * 60)
    sci_fi_movies = get_recommendations("Sci-Fi", min_rating=8.0)
    
    if sci_fi_movies:
        for movie in sci_fi_movies:
            print(f"✓ {movie['title']} ({movie['year']}) - Rating: {movie['rating']}")
    else:
        print("No hay películas con esos criterios")
    
    print("\n")
    
    # Ejemplo 2: Películas de Crime con rating > 8.5
    print("BÚSQUEDA 2: Películas de Crimen con rating > 8.5")
    print("-" * 60)
    crime_movies = get_recommendations("Crime", min_rating=8.5)
    
    if crime_movies:
        for movie in crime_movies:
            print(f"✓ {movie['title']} ({movie['year']}) - Rating: {movie['rating']}")
    else:
        print("No hay películas con esos criterios")
    
    print("\n")
    
    # Ejemplo 3: Películas de Action con rating > 7.0
    print("BÚSQUEDA 3: Películas de Acción con rating > 7.0")
    print("-" * 60)
    action_movies = get_recommendations("Action", min_rating=7.0)
    
    if action_movies:
        for movie in action_movies:
            print(f"✓ {movie['title']} ({movie['year']}) - Rating: {movie['rating']}")
    else:
        print("No hay películas con esos criterios")
    
    print("\n")

# Ejecutar si es el archivo principal
if __name__ == "__main__":
    main()