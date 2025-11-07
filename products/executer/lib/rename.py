import os

def rename_resume(sku, filename):
    if sku == '':
        return filename

    suffix1 = sku[0]
    suffix2 = sku[:2]
    ext = os.path.splitext(filename)[1]
    
    if suffix2 == 'RX' or suffix2 == 'SH':
        return filename
    
    if suffix1 == 'E' or suffix1 == 'H' or suffix1 == 'Z':
        return filename

    if ext[1:] != 'pdf':
        return filename
    
    return sku + 'rejime' + ext

def rename_download(sku, filename):
    if filename == '':
        return ''
    
    return sku + os.path.splitext(filename)[1]

