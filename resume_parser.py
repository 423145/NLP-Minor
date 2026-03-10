from pdfminer.high_level import extract_text

def extract_resume_text(file_path):
    try:
        text = extract_text(file_path)
        return text
    except Exception as e:
        print("Error reading resume:", e)
        return None


if __name__ == "__main__":
    
    resume_path = "resumes/sample_resume.pdf"
    
    text = extract_resume_text(resume_path)

    if text:
        print("\n------ Resume Text ------\n")
        print(text)  