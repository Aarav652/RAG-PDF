# 1.import important modules
from pypdf import PdfReader
import json

# 2.set the path of the PDF file, writer and reader object
pdf_path = "PDF/DATA SCIENCE HAND-BOOK.pdf"
reader = PdfReader(pdf_path)


# 3.all text with page number
all_text = []

# 4.extract text from each page and store it in the list=all_text with page number
for i in range(len(reader.pages)):
  text = reader.pages[i].extract_text() or ""
  all_text.append({"page": i+1, "text": text})

# 5.convert the list to json and save it in extracted_json
with open("extracted_json/extracted_text.json", "w", encoding="utf-8") as f:
  json.dump(all_text, f, ensure_ascii=False, indent=4)





