def create_constraint(session):
    session.run("""
        CREATE CONSTRAINT person_id_unique IF NOT EXISTS
        FOR (p:Person) REQUIRE p.id IS UNIQUE
    """).consume()


def load_people(session, people):
    for p in people:
        session.run("""
            MERGE (person:Person {id: $id})
            SET person.name = $name, person.interests = $interests
        """, id=p["id"], name=p["name"], interests=p["interests"]).consume()


def load_friendships(session, friendships):
    for a, b in friendships:
        if a == b:
            continue
        left, right = sorted((a, b))
        rec = session.run("""
            MATCH (l:Person {id: $left})
            MATCH (r:Person {id: $right})
            MERGE (l)-[:FRIEND]->(r)
            RETURN l IS NOT NULL AND r IS NOT NULL AS ok
        """, left=left, right=right).single()
        if rec is None or not rec["ok"]:
            raise ValueError(f"Не найдены пользователи для пары ({left}, {right})")


def get_counts(session):
    people = session.run("MATCH (p:Person) RETURN count(p) AS c").single()["c"]
    friends = session.run("MATCH ()-[f:FRIEND]->() RETURN count(f) AS c").single()["c"]
    return people, friends
