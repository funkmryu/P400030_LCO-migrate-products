import re
import csv
from collections import defaultdict
from pprint import pprint

# main の sku から二文字目を除外したもの
def get_resume_sku(item):
    return str(item['item_sku'][0] + item['item_sku'][2:])

# item_name の先頭から sku を取得する
def get_alter_sku_on_suffix(item):
    sku = item['item_name'].split()[0]
    
    if 'HS' == sku[:2]:
        return sku[0] + sku[2:]
    
    return str(sku)

def get_alter_sku_on_icfn(item):
    sku = item['item_content_file_name'].split('（')[0]
    return sku

# 媒体レジュメかつRX系付属資料が存在するかどうか
def exists_rx_in(resumes):
    for resume in resumes:
        if 'RX' == resume['item_sku'][:2]:
            return True
    
    return False

# HX VST で
def exists_hx_in(resumes):
    for resume in resumes:
        if 'HX' == resume['item_sku'][:2]:
            return True
    
    return False

def is_sku_mache_on_other_way(main, mains, resource):
    # item_name の suffix
    if get_resume_sku(main) == get_alter_sku_on_suffix(resource):
        return True

    if get_whole_resume_with_child(mains, False) == get_alter_sku_on_suffix(resource):
        return True

    if get_whole_resume_with_child(mains, True)  == get_alter_sku_on_suffix(resource):
        return True

    if get_resume_sku(main) == get_alter_sku_on_icfn(resource):
        return True
    
    # item_content_file_namme
    if get_resume_sku(main) == get_alter_sku_on_icfn(resource):
        return True
    
    if existsInWholeResume(main, resource, get_alter_sku_on_icfn):
        return True

    if existsInWholeResume(main, resource, get_alter_sku_on_suffix):
        return True

    return False

# ~ で包括的なsku表現を作成
def get_whole_resume_with_child(mains, isReverse):
    resume_skus = []
    for main in mains:
        resume_skus.append(get_resume_sku(main))

    new = sorted(resume_skus, reverse=isReverse)
    
    # このチルダは特別
    return str(new[0] + '～' + new[-1])

def existsInWholeResume(main, resource, get_func):
    suffix = get_func(resource)
    between = []

    # ~ で分割
    skus = suffix.split('～')

    first_sku = skus[0]
    last_sku = skus[-1]

    if len(skus) >= 2 and check_string(first_sku) and check_string(last_sku):
        for i in range(int(first_sku[1:]), int(last_sku[1:]) + 1):
            if first_sku[:1] == last_sku[:1]:
                between.append(str(first_sku[:1] + str(i)))

    if get_resume_sku(main) in between:
        return True
    
    return False

def check_string(input_string):
    if not re.match("^[a-zA-Z]{1}", input_string):
        return False

    if not re.match("^[0-9]{4}$", input_string[1:]):
        return False
    
    return True

# 空かどうか
def is_dict_empty(my_dict):
    return not bool(my_dict)

def convert(filename, medium_type):
    compose = defaultdict(dict)
    added_resumes = []
    unexpected = []
    
    with open('./resources/originals/{}/{}'.format(medium_type, filename)) as f:
        results = defaultdict(dict)

        # main と resume と attached_tool に分ける
        for row in csv.DictReader(f):
            medium = row['item_medium']

            # MBResumeは移行対象外
            if medium == '10':
                continue
            
            if medium == '11':
                if 'attacheds' not in results[row['unit_id']]:
                    results[row['unit_id']]['attacheds'] = []

                results[row['unit_id']]['attacheds'].append(row)
                continue
            
            if medium == '4' and medium_type == 'dl':
                continue
            
            if medium == '4':
                if 'resumes' not in results[row['unit_id']]:
                    results[row['unit_id']]['resumes'] = []

                results[row['unit_id']]['resumes'].append(row)
            else:
                if 'mains' not in results[row['unit_id']]:
                    results[row['unit_id']]['mains'] = []

                results[row['unit_id']]['mains'].append(row)

        for key, vals in dict(results).items():
            digicons = []
            added_resumes = []
            mains   = vals.get('mains', [])
            resumes = vals.get('resumes', [])
            attacheds = vals.get('attacheds', [])

            for main in mains:
                used_resumes = []
                digicon = {'main': main, 'resume': {}, 'attached': {}}
            
                # item_sku から
                for resume in resumes:
                    if get_resume_sku(main) == resume['item_sku']:
                        digicon['resume'] = resume
                        used_resumes.append(resume)
                        added_resumes.append(resume)

                # item_name の suffix から
                if is_dict_empty(digicon.get('resume', {})):
                    for resume in resumes:
                        if is_sku_mache_on_other_way(main, mains, resume):
                            digicon['resume'] = resume
                            used_resumes.append(resume)
                            added_resumes.append(resume)

                # 付属資料
                if attacheds is not None:
                    for attd in attacheds:
                        if is_sku_mache_on_other_way(main, mains, attd):
                            digicon['attached'] = attd
                            used_resumes.append(resume)
                            added_resumes.append(attd)

                # すでにペアのレジュメは存在するもののRX系の別冊参考資料が存在する場合を考慮に含めたい
                # attached_tool にぶっ込みたいが、attached_tool が空であることを保証しなくてはならない
                # 先に attached_tool があるパターンを見ておく
                if is_dict_empty(digicon.get('resume', {})) == False and exists_rx_in(resumes) and is_dict_empty(digicon.get('attached', {})):
                    for resume in list(filter(lambda x: x['item_sku'].startswith("RX"), resumes)):
                        if digicon['resume']['item_id'] != resume['item_id']:
                            if is_sku_mache_on_other_way(main, mains, resume):
                                digicon['attached'] = resume
                                used_resumes.append(resume)
                                added_resumes.append(resume)
                
                if is_dict_empty(digicon.get('resume', {})) == False and exists_hx_in(resumes) and is_dict_empty(digicon.get('attached', {})):
                    for resume in list(filter(lambda x: x['item_sku'].startswith("HX"), resumes)):
                        if digicon['resume']['item_id'] != resume['item_id']:
                            if is_sku_mache_on_other_way(main, mains, resume):
                                digicon['attached'] = resume
                                used_resumes.append(resume)
                                added_resumes.append(resume)

                for resume in resumes:
                    if 'RX' == resume['item_sku'][:2] and \
                        resume['item_sku'] not in [data['item_sku'] for data in used_resumes] and \
                        is_dict_empty(digicon.get('resume', {})):
                            digicon['resume'] = resume
                            used_resumes.append(resume)
                            added_resumes.append(resume)
                
                # それでも見当たらなかった場合
                if is_dict_empty(digicon.get('resume', {})) and len(resumes) != 0:
                    print('there is no pair resume', key, main['item_sku'])
                    unexpected.append(key)
                
                digicons.append(digicon)
            
            # 売れ残りレジュメを一覧化
            for resume in resumes:
                if resume['item_sku'] not in [data['item_sku'] for data in added_resumes]:
                    print('残レジュメ')
                    pprint(resume['item_sku'])

            compose[key] = digicons

    pprint(set(unexpected))
    pprint(len(unexpected))
    
    return compose

