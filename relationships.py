# Funciones para crear relaciones entre nodos

def create_rating(tx, user_id: str, movie_id: int, rating: int, timestamp: int):
    # Crea o actualiza la relación RATED entre User y Movie
    tx.run(
        """
        MATCH (u:User {userId: $userId})
        MATCH (m:Movie {movieId: $movieId})
        MERGE (u)-[r:RATED]->(m)
        SET r.rating = $rating, r.timestamp = $timestamp
        """,
        userId=user_id,
        movieId=movie_id,
        rating=rating,
        timestamp=timestamp,
    )


def create_acted_in(tx, actor_tmdb_id: int, movie_id: int, role: str):
    # Crea o actualiza la relación ACTED_IN entre Actor y Movie
    tx.run(
        """
        MATCH (a:Actor {tmdbId: $tmdbId})
        MATCH (m:Movie {movieId: $movieId})
        MERGE (a)-[r:ACTED_IN]->(m)
        SET r.role = $role
        """,
        tmdbId=actor_tmdb_id,
        movieId=movie_id,
        role=role,
    )


def create_directed(tx, director_tmdb_id: int, movie_id: int, role: str):
    # Crea o actualiza la relación DIRECTED entre Director y Movie
    tx.run(
        """
        MATCH (d:Director {tmdbId: $tmdbId})
        MATCH (m:Movie {movieId: $movieId})
        MERGE (d)-[r:DIRECTED]->(m)
        SET r.role = $role
        """,
        tmdbId=director_tmdb_id,
        movieId=movie_id,
        role=role,
    )


def create_in_genre(tx, movie_id: int, genre_name: str):
    # Crea la relación IN_GENRE entre Movie y Genre
    tx.run(
        """
        MATCH (m:Movie {movieId: $movieId})
        MATCH (g:Genre {name: $name})
        MERGE (m)-[:IN_GENRE]->(g)
        """,
        movieId=movie_id,
        name=genre_name,
    )
