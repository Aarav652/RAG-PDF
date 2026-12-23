# 1.modules
import json
from pypdf import PdfWriter


# 2.reading the extracted text and load it as json.
with open("extracted_json/extracted_text.json", "r", encoding="utf-8") as f:
    data = json.load(f)


# 3.making a new pdf file for every 10 pages of the extracted 
# text and storing them in the WORKING-Pdf directory.
page_no=0
pdf_no=1
band_10_pages=[]
for page in data:
    page_no+=1
    band_10_pages.append(page)
    if page_no==10:
        with open(f'WORKING-Pdf/{pdf_no}.json','w',encoding='utf-8') as f:
            json.dump(band_10_pages,f,ensure_ascii=False,indent=4)

        pdf_no+=1
        page_no=0
        band_10_pages=[]