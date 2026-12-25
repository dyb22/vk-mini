# Мини-соцсеть на Neo4j

Практическая работа. Загрузка пользователей и дружб в Neo4j, поиск друзей,
общих друзей, расстояния 2 и рекомендации.

## Требования

- Python 3.10+
- Neo4j (Docker, Desktop или Colab)
- pip install -r requirements.txt

## Запуск Neo4j (Docker)

docker run --name neo4j -p 7474:7474 -p 7687:7687 -e NEO4J_AUTH=neo4j/password -d neo4j:latest

## Настройка

NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=password
DATASET_PATH=data/dataset.json

## Команды

python -m app.main --load
python -m app.main --counts
python -m app.main --friends 1
python -m app.main --common 1 2
python -m app.main --second 1
python -m app.main --recommend 1 --limit 10

## Модель данных

- Узел Person {id, name, interests}
- Связь -[:FRIEND]- одна направленная на пару, читается без направления
- Ограничение уникальности на Person.id
