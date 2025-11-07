import sshtunnel

def connect():
    with sshtunnel.SSHTunnelForwarder(
        ("www.legacy-cloud.net", 22),
        ssh_username="deployer", 
        ssh_pkey="/Users/nakamuraryusei/.ssh/bodrigs_key", 
        remote_bind_address=("tf-3qwr27vfejeo7do6gb4jh2h3bi.chhiwyhw3k6u.ap-northeast-1.rds.amazonaws.com", 5432)) as server:

        return server
