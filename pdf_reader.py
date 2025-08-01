import fitz

def read_pdf(file_path):
    doc = fitz.open(file_path)
    all_text = ""
    
    for page_num in range(len(doc)):
        page = doc[page_num]
        all_text += page.get_text()
        
    doc.close()
    return all_text

if __name__ == "__main__":
    file_path = "Dale_ Carnegie-How_to_win_friends_and_influence_people-Simon_and_Schuster.pdf"
    try:
        content = read_pdf(file_path)
        print("PDF content successfully read.")
        print("-" * 25)
        print(content[:500])
        print("-" * 25)
    except Exception as e:
        print(f"An error occurred while reading the PDF: {e}")    
    