import csv
from collections import defaultdict
import pprint

symbol = [
          'D', # CD
          'J', # DVD
          'E', # DL
          'S', # ST
          '',  # Resume
          '',  # Binder
          'X', # Apdx
          '',  # Ticket
          'M', # VST
          '', # SST
          '', # MBResume
          '', # Tool
        ]

with open('./_Apdx_SELECT_p_id_as_product_id_p_name_as_product_name_p_code_as_202404041642.csv') as f:
    reader = csv.DictReader(f)
    results = defaultdict(dict)
    count = 0

    # {unit_id: {'target_sku': '***', 'resume_sku': '***'}}
    for row in reader:
        item_sku = str.strip(row['item_sku'])

        if row['item_medium'] == '4':
            results[row['unit_id']].update({'resume_sku': item_sku})
        else:
            results[row['unit_id']].update({'target_sku': item_sku, 'target_medium': row['item_medium']})
            
        results[row['unit_id']].update({'product_id': row['product_id']})

    
    for key, vals in dict(results).items():
        
        # 媒体文字と媒体IDが同じか
        medium_str = vals['target_sku'][:1]
        if medium_str != symbol[int(vals['target_medium'])]:
            print('Medium Match Fail: ', key, vals)
            count += 1

    print('fail: ', count)
    pprint.pprint(len(results))
