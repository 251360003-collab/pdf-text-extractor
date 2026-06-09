import PyPDF2

pdf_file = open("ecotourism.pdf", "rb")

reader = PyPDF2.PdfReader(pdf_file)

text = ""

for page in reader.pages:
    text += page.extract_text() + "\n"

with open("extracted_text.txt", "w", encoding="utf-8") as file:
    file.write(text)

pdf_file.close()

print("PDF text extracted successfully!")