import csv
from collections import defaultdict
import pprint

with open('') as f:
    reader = csv.DictReader(f)
    results = defaultdict(dict)
    count = 0

    # {unit_id: {'target_sku': '***', 'resume_sku': '***'}}
    for row in reader:
        item_sku = str.strip(row['item_sku'])

        if row['item_medium'] == '4':
            results[row['unit_id']]['resume_sku'] += row['resume_sku']
        else:
            results[row['unit_id']].update({'target_sku': item_sku, 'target_medium': row['item_medium']})
            
        results[row['unit_id']].update({'product_id': row['product_id']})

    
    for key, vals in dict(results).items():
        
        # 媒体文字と媒体IDが同じか
        medium_str = vals['target_sku'][:2]
        if medium_str != 'SX' and medium_str != 'SH':
            print('Medium Match Fail: ', key, vals)
            count += 1

    print('fail: ', count)
    pprint.pprint(len(results))
