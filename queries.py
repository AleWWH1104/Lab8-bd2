# Funciones de consulta para el inciso 3

def find_user(tx, user_id: str) -> list:
    # Busca un usuario por su userId y retorna sus propiedades
    result = tx.run(
        "MATCH (u:User {userId: $userId}) RETURN u",
        userId=user_id,
    )
    return [record["u"] for record in result]


def find_movie(tx, movie_id: int) -> list:
    # Busca una película por su movieId y retorna sus propiedades
    result = tx.run(
        "MATCH (m:Movie {movieId: $movieId}) RETURN m",
        movieId=movie_id,
    )
    return [record["m"] for record in result]


def find_user_with_ratings(tx, user_id: str) -> list:
    # Busca un usuario junto con todas sus relaciones RATED hacia películas
    result = tx.run(
        """
        MATCH (u:User {userId: $userId})-[r:RATED]->(m:Movie)
        RETURN u, r, m
        """,
        userId=user_id,
    )
    return [
        {
            "usuario": record["u"],
            "rating": record["r"],
            "pelicula": record["m"],
        }
        for record in result
    ]
