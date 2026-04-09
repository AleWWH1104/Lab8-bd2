# Funciones para crear nodos en el grafo

def create_user(tx, user_id: str, name: str):
    # Crea o actualiza un nodo User
    tx.run(
        "MERGE (u:User {userId: $userId}) SET u.name = $name",
        userId=user_id,
        name=name,
    )


def create_movie(tx, movie_id: int, title: str, year: int, plot: str):
    # Crea o actualiza un nodo Movie con propiedades básicas
    tx.run(
        """
        MERGE (m:Movie {movieId: $movieId})
        SET m.title = $title, m.year = $year, m.plot = $plot
        """,
        movieId=movie_id,
        title=title,
        year=year,
        plot=plot,
    )


def create_full_movie(tx, data: dict):
    # Crea o actualiza un nodo Movie con todas las propiedades del inciso 4
    tx.run(
        """
        MERGE (m:Movie {movieId: $movieId})
        SET m.title       = $title,
            m.tmdbId      = $tmdbId,
            m.released    = $released,
            m.imdbRating  = $imdbRating,
            m.year        = $year,
            m.imdbId      = $imdbId,
            m.runtime     = $runtime,
            m.countries   = $countries,
            m.imdbVotes   = $imdbVotes,
            m.url         = $url,
            m.revenue     = $revenue,
            m.plot        = $plot,
            m.poster      = $poster,
            m.budget      = $budget,
            m.languages   = $languages
        """,
        **data,
    )


def create_actor(
    tx,
    tmdb_id: int,
    name: str,
    born: str,
    died: str,
    born_in: str,
    url: str,
    imdb_id: int,
    bio: str,
    poster: str,
):
    # Crea o actualiza un nodo con labels Person y Actor
    tx.run(
        """
        MERGE (p:Person:Actor {tmdbId: $tmdbId})
        SET p.name   = $name,
            p.born   = $born,
            p.died   = $died,
            p.bornIn = $bornIn,
            p.url    = $url,
            p.imdbId = $imdbId,
            p.bio    = $bio,
            p.poster = $poster
        """,
        tmdbId=tmdb_id,
        name=name,
        born=born,
        died=died,
        bornIn=born_in,
        url=url,
        imdbId=imdb_id,
        bio=bio,
        poster=poster,
    )


def create_director(
    tx,
    tmdb_id: int,
    name: str,
    born: str,
    died: str,
    born_in: str,
    url: str,
    imdb_id: int,
    bio: str,
    poster: str,
):
    # Crea o actualiza un nodo con labels Person y Director
    tx.run(
        """
        MERGE (p:Person:Director {tmdbId: $tmdbId})
        SET p.name   = $name,
            p.born   = $born,
            p.died   = $died,
            p.bornIn = $bornIn,
            p.url    = $url,
            p.imdbId = $imdbId,
            p.bio    = $bio,
            p.poster = $poster
        """,
        tmdbId=tmdb_id,
        name=name,
        born=born,
        died=died,
        bornIn=born_in,
        url=url,
        imdbId=imdb_id,
        bio=bio,
        poster=poster,
    )


def create_genre(tx, name: str):
    # Crea o actualiza un nodo Genre
    tx.run("MERGE (g:Genre {name: $name})", name=name)
