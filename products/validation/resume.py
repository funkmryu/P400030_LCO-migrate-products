import csv
from collections import defaultdict
import pprint
import re

def is_match(string: str):
    return bool(re.fullmatch(r'[A-Za-z]\d{4}H?', string)) or bool(re.fullmatch(r'\d{4}T\d{3}', string))


with open('./_Resume_SELECT_p_id_as_product_id_p_name_as_product_name_p_code__202404041126.csv') as f:
    reader = csv.DictReader(f)
    results = defaultdict(dict)

    # sku の 末尾の H の意味とは
    for row in reader:
        item_sku = str.strip(row['item_sku'])

        if row['item_medium'] == '4':
            results[row['unit_id']].update({'resume_sku': item_sku})
        else:
            results[row['unit_id']].update({'target_sku': item_sku, 'target_medium': row['item_medium']})
            
        results[row['unit_id']].update({'product_id': row['product_id']})
    
    for key, vals in dict(results).items():
        if is_match(vals['resume_sku']) == False:
            print(f"'{key, vals}' は指定されたパターンにマッチしません。")
        
    pprint.pprint(len(results))
