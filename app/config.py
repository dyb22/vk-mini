import os

URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
USER = os.getenv("NEO4J_USER", "neo4j")
PASSWORD = os.getenv("NEO4J_PASSWORD", "password")
AUTH = (USER, PASSWORD)

DATASET_PATH = os.getenv(
    "DATASET_PATH",
    os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "dataset.json"),
)
