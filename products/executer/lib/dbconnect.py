import psycopg2

def connect(server):
    db_config = {
        'host': 'localhost',
        'port': server.local_bind_port,
        'user': 'readonly_user',
        'password': 'MueNeo4Izi',
        'database': 'bodrigs_production_db'
    }

    with psycopg2.connect(**db_config) as conn:
        return conn.cursor()
