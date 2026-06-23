'''
@ Name  :- Om Amol Ujad
@ Email :- omujad08@gmail.com
@ Topic :- Automated Resume Parser    
'''



import pdfplumber
import spacy
import re

nlp = spacy.load("en_core_web_sm")

def extract_text(pdf_path):
    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"

    return text

def extract_info(text):
    doc = nlp(text)

    name = ""
    skills = []

    # Extract Name
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            name = ent.text
            break

    # Email
    email = re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    # Phone
    phone = re.findall(
        r"\+?\d[\d\s\-]{8,15}",
        text
    )

    skill_list = [
        "Python",
        "Java",
        "C++",
        "JavaScript",
        "Flask",
        "SQL",
        "HTML",
        "CSS",
        "Machine Learning"
    ]

    for skill in skill_list:
        if skill.lower() in text.lower():
            skills.append(skill)

    return {
        "Name": name,
        "Email": email[0] if email else "",
        "Phone": phone[0] if phone else "",
        "Skills": ", ".join(skills)
    }