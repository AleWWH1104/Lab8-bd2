# Lab 08 — The Nodes World Cup Part I

## Requisitos
- Python 3.11+
- [uv](https://github.com/astral-sh/uv)

## Configuración

1. Instalar dependencias con uv:
   ```bash
   uv sync
   ```

2. Editar `config.py` con las credenciales de tu instancia AuraDB:
   ```python
   URI = "neo4j+s://xxxxxxxx.databases.neo4j.io"
   USER = "neo4j"
   PASSWORD = "tu-password"
   ```

## Ejecución

```bash
uv run python main.py
```

## Estructura

| Archivo           | Contenido                                      |
|-------------------|------------------------------------------------|
| `config.py`       | Credenciales de conexión                       |
| `connection.py`   | Driver de Neo4j                                |
| `nodes.py`        | Funciones para crear nodos                     |
| `relationships.py`| Funciones para crear relaciones                |
| `queries.py`      | Funciones de búsqueda (inciso 3)               |
| `data.py`         | Datos de prueba para incisos 2 y 4             |
| `main.py`         | Orquesta los 4 incisos                         |
