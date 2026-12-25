def get_friends(session, person_id):
    res = session.run("""
        MATCH (:Person {id: $id})-[:FRIEND]-(f:Person)
        RETURN f.id AS id, f.name AS name
        ORDER BY name, id
    """, id=person_id)
    return [dict(r) for r in res]


def get_common_friends(session, a, b):
    res = session.run("""
        MATCH (:Person {id: $a})-[:FRIEND]-(f:Person)-[:FRIEND]-(:Person {id: $b})
        RETURN DISTINCT f.id AS id, f.name AS name
        ORDER BY name, id
    """, a=a, b=b)
    return [dict(r) for r in res]


def get_second_degree(session, person_id):
    res = session.run("""
        MATCH (me:Person {id: $id})-[:FRIEND]-(:Person)-[:FRIEND]-(cand:Person)
        WHERE cand <> me AND NOT (me)-[:FRIEND]-(cand)
        RETURN DISTINCT cand.id AS id, cand.name AS name
        ORDER BY name, id
    """, id=person_id)
    return [dict(r) for r in res]


def get_recommendations(session, person_id, limit=10):
    res = session.run("""
        MATCH (me:Person {id: $id})-[:FRIEND]-(common:Person)-[:FRIEND]-(cand:Person)
        WHERE cand <> me AND NOT (me)-[:FRIEND]-(cand)
        WITH cand, collect(DISTINCT common) AS commons
        RETURN cand.id AS id,
               cand.name AS name,
               size(commons) AS common_count,
               [c IN commons | c.name] AS common_names
        ORDER BY common_count DESC, name ASC, id ASC
        LIMIT $limit
    """, id=person_id, limit=limit)
    return [dict(r) for r in res]
