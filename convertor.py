import os

import openpyxl


from ABBYY import CloudOCR

def convertor(file_name):
    '''Converts pdf file to xlsx format (excel)'''
    ocr_engine = CloudOCR(
        application_id=os.environ['ABBYY_APPID'],
        password=os.environ['ABBYY_PASSWORD'],
    )


    pdf = open(f'{file_name}.pdf', 'rb')
    file = {pdf.name: pdf}

    result = ocr_engine.process_and_download(
        file, exportFormat='xlsx', language='English')

    with open(f'{file_name}.xlsx', 'wb') as f:
        f.write(result['xlsx'].getbuffer())
