import argparse
import sys

from neo4j import GraphDatabase
from neo4j.exceptions import ServiceUnavailable

from app import config
from app.generator import load_or_create_dataset
from app.loader import (
    create_constraint, load_people, load_friendships, get_counts,
)
from app.queries import (
    get_friends, get_common_friends, get_second_degree, get_recommendations,
)


def connect():
    driver = GraphDatabase.driver(config.URI, auth=config.AUTH)
    try:
        driver.verify_connectivity()
    except ServiceUnavailable:
        driver.close()
        raise
    return driver


def cmd_load(session, data):
    create_constraint(session)
    load_people(session, data["people"])
    load_friendships(session, data["friendships"])
    pc, fc = get_counts(session)
    print(f"Пользователей: {pc}, связей дружбы: {fc}")


def main():
    parser = argparse.ArgumentParser(description="Мини-соцсеть на Neo4j")
    parser.add_argument("--load", action="store_true", help="Загрузить данные")
    parser.add_argument("--counts", action="store_true", help="Показать счётчики")
    parser.add_argument("--friends", type=int, metavar="ID")
    parser.add_argument("--common", nargs=2, type=int, metavar=("A", "B"))
    parser.add_argument("--second", type=int, metavar="ID")
    parser.add_argument("--recommend", type=int, metavar="ID")
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()

    data = load_or_create_dataset(config.DATASET_PATH)
    driver = connect()

    try:
        with driver.session() as session:
            if args.load:
                cmd_load(session, data)
            if args.counts:
                pc, fc = get_counts(session)
                print(f"Пользователей: {pc}, связей дружбы: {fc}")
            if args.friends is not None:
                print(f"Друзья пользователя {args.friends}:")
                for r in get_friends(session, args.friends):
                    print(f"  {r['id']}: {r['name']}")
            if args.common:
                a, b = args.common
                print(f"Общие друзья {a} и {b}:")
                for r in get_common_friends(session, a, b):
                    print(f"  {r['id']}: {r['name']}")
            if args.second is not None:
                print(f"Пользователи на расстоянии 2 от {args.second}:")
                for r in get_second_degree(session, args.second):
                    print(f"  {r['id']}: {r['name']}")
            if args.recommend is not None:
                print(f"Рекомендации для {args.recommend}:")
                for r in get_recommendations(session, args.recommend, args.limit):
                    print(f"  {r['id']}: {r['name']} — общих: {r['common_count']}, "
                          f"через: {', '.join(r['common_names'])}")
    finally:
        driver.close()


if __name__ == "__main__":
    sys.exit(main())
