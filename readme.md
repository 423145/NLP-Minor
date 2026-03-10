# NLP Resume Analyzer & Job Skill Matcher

An NLP-based system that analyzes resumes and matches them with job descriptions using transformer embeddings.

## Features

- Resume skill extraction
- Job description skill extraction
- Semantic matching using Sentence Transformers
- Skill gap analysis
- Skill recommendation
- Candidate ranking
- Streamlit dashboard

## Tech Stack

Python  
spaCy  
Sentence Transformers (BERT-based)  
Scikit-learn  
Streamlit  

## NLP Techniques Used

- Tokenization
- Lemmatization
- Skill extraction
- Semantic embeddings
- Cosine similarity

## How to Run

Install dependencies:

pip install -r requirements.txt

Run the Streamlit app:

streamlit run streamlit_app.py (for ranking of two or more resumes)


streamlit run streamlit_resume.py (for detailed checiking for a single resume with job description)
