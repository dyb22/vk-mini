import json
import os
import random

FIRST_NAMES = ["Алексей", "Мария", "Иван", "Ольга", "Дмитрий", "Анна",
               "Сергей", "Екатерина", "Павел", "Наталья", "Андрей", "Юлия"]
LAST_NAMES = ["Иванов", "Петрова", "Сидоров", "Козлова", "Смирнов",
              "Волкова", "Морозов", "Новикова", "Фёдоров", "Зайцева"]
INTERESTS = ["музыка", "спорт", "чтение", "кино", "кулинария",
             "путешествия", "фотография", "программирование", "танцы", "игры"]


def generate_dataset(num_people=30, edge_probability=0.15, seed=42):
    random.seed(seed)
    people = []
    for i in range(1, num_people + 1):
        name = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
        interests = random.sample(INTERESTS, k=random.randint(2, 4))
        people.append({"id": i, "name": name, "interests": interests})

    edges = set()
    for i in range(1, num_people + 1):
        for j in range(i + 1, num_people + 1):
            if random.random() < edge_probability:
                edges.add((i, j))

    return {"people": people, "friendships": [list(e) for e in sorted(edges)]}


def load_or_create_dataset(path):
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        data = generate_dataset()
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return data
    with open(path, encoding="utf-8") as f:
        return json.load(f)
