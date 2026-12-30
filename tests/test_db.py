from macs.db import init, connect


def test_db():
    init()

    with connect() as c:
        orders = c.execute(
            "SELECT COUNT(*) AS count FROM orders"
        ).fetchone()

        policies = c.execute(
            "SELECT COUNT(*) AS count FROM knowledge_documents"
        ).fetchone()

        assert orders["count"] > 0
        assert policies["count"] > 0