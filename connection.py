from neo4j import GraphDatabase
from config import URI, USER, PASSWORD


def get_driver():
    # Retorna un driver conectado a la instancia de AuraDB
    return GraphDatabase.driver(URI, auth=(USER, PASSWORD))


def close_driver(driver):
    # Cierra la conexión con la base de datos
    driver.close()
