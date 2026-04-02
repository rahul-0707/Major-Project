import PyPDF2

try:
    with open("mental health ai major.pdf", "rb") as file:
        reader = PyPDF2.PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        
        with open("pdf_content.txt", "w", encoding="utf-8") as out:
            out.write(text)
        print("Successfully extracted to pdf_content.txt")
except Exception as e:
    print(f"Error: {e}")
