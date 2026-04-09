from connection import get_driver, close_driver
from nodes import (
    create_user,
    create_movie,
    create_full_movie,
    create_actor,
    create_director,
    create_genre,
)
from relationships import (
    create_rating,
    create_acted_in,
    create_directed,
    create_in_genre,
)
from queries import find_user, find_movie, find_user_with_ratings
from data import (
    USERS, MOVIES, RATINGS,
    GENRES, FULL_MOVIES, ACTORS, DIRECTORS,
    ACTED_IN, DIRECTED, IN_GENRE,
    COMPLEX_USERS, COMPLEX_RATINGS,
)


# --- Inciso 2 ---

def populate_basic_graph(driver):
    # Crea usuarios, películas y ratings del grafo básico
    with driver.session() as session:
        for u in USERS:
            session.execute_write(create_user, u["userId"], u["name"])

        for m in MOVIES:
            session.execute_write(create_movie, m["movieId"], m["title"], m["year"], m["plot"])

        for r in RATINGS:
            session.execute_write(create_rating, r["userId"], r["movieId"], r["rating"], r["timestamp"])


# --- Inciso 3 ---

def demo_queries(driver):
    # Ejecuta y muestra las tres consultas requeridas
    with driver.session() as session:
        usuario = session.execute_read(find_user, "u1")
        print("find_user('u1'):", usuario)

        pelicula = session.execute_read(find_movie, 1)
        print("find_movie(1):", pelicula)

        usuario_con_ratings = session.execute_read(find_user_with_ratings, "u1")
        print("find_user_with_ratings('u1'):", usuario_con_ratings)


# --- Inciso 4 ---

def populate_complex_graph(driver):
    # Crea el grafo complejo con actores, directores, géneros y relaciones
    with driver.session() as session:
        for g in GENRES:
            session.execute_write(create_genre, g)

        for m in FULL_MOVIES:
            session.execute_write(create_full_movie, m)

        for a in ACTORS:
            session.execute_write(
                create_actor,
                a["tmdb_id"], a["name"], a["born"], a["died"],
                a["born_in"], a["url"], a["imdb_id"], a["bio"], a["poster"],
            )

        for d in DIRECTORS:
            session.execute_write(
                create_director,
                d["tmdb_id"], d["name"], d["born"], d["died"],
                d["born_in"], d["url"], d["imdb_id"], d["bio"], d["poster"],
            )

        for rel in ACTED_IN:
            session.execute_write(create_acted_in, rel["actor_tmdb_id"], rel["movie_id"], rel["role"])

        for rel in DIRECTED:
            session.execute_write(create_directed, rel["director_tmdb_id"], rel["movie_id"], rel["role"])

        for rel in IN_GENRE:
            session.execute_write(create_in_genre, rel["movie_id"], rel["genre"])

        for u in COMPLEX_USERS:
            session.execute_write(create_user, u["userId"], u["name"])

        for r in COMPLEX_RATINGS:
            session.execute_write(create_rating, r["userId"], r["movieId"], r["rating"], r["timestamp"])


def main():
    driver = get_driver()

    populate_basic_graph(driver)
    demo_queries(driver)
    populate_complex_graph(driver)

    close_driver(driver)


if __name__ == "__main__":
    main()
