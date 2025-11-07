import csv
import lib.tunnel
import lib.dbconnect
from query import query


def output_csv(filename, query):
    with lib.tunnel.connect() as server:
        print(f"local bind port: {server.local_bind_port}")

        with lib.dbconnect.connect(server) as cur:
            cur.execute(query)
            results = cur.fetchall()

            with open('resources/patterns/{}'.format(filename), mode='w', newline='') as file:
                csv_writer = csv.writer(file)
                csv_writer.writerow([desc[0] for desc in cur.description])
                csv_writer.writerows(results)
                
                print(filename, 'done')

# 実行              
output_csv('whole_patterns.csv', query.query)
output_csv('dl_patterns.csv', query.query_dl_patterns)
output_csv('st_patterns.csv', query.query_st_patterns)
output_csv('vst_patterns.csv', query.query_vst_patterns)
output_csv('other_patterns.csv', query.query_other_patterns)