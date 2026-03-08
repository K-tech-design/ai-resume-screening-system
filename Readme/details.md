# AI Resume Screening and Candidate Matching System

## Overview

The **AI Resume Screening and Candidate Matching System** is an intelligent recruitment tool designed to help recruiters identify the most suitable candidates for a job role quickly and efficiently.

The system combines **rule-based evaluation** with **Natural Language Processing (NLP)** techniques to analyze resumes and rank candidates according to their relevance to a job description.

The ranking process evaluates candidates based on:

* Technical skill match
* Domain relevance
* Professional experience
* Semantic similarity between resume content and job description

An interactive web interface built with **Streamlit** allows recruiters to input job requirements and instantly receive a ranked list of the most suitable candidates.

## Key Features

* Hybrid candidate ranking system (Rule-based + NLP)
* Semantic similarity using transformer embeddings
* Skill-based candidate filtering
* Domain relevance scoring
* Experience-based evaluation
* Fast candidate retrieval using precomputed embeddings
* Interactive recruitment dashboard with Streamlit

## Project Structure

project-root
│
├── app
│   ├── app.py
│   └── resume_engine.py
│
├── Data
│   ├── cleaned_resumes.csv
│   ├── parsed_resumes.csv
│   ├── nlp_data.csv
│   └── resume_data.pkl
│
├── notebook
│   ├── 01_data_preprocessing.ipynb
│   └── 02_nlp_hybrid_resume_engine.ipynb
│
└── README.md

## System Workflow

### 1. Resume Data Preprocessing

Resume data is cleaned and structured using a preprocessing pipeline.

Tasks performed include:

* Cleaning resume text
* Extracting technical skills
* Identifying candidate domain
* Extracting years of experience

The preprocessing step produces a structured dataset used for candidate evaluation.

### 2. NLP Feature Generation

Resumes are converted into **semantic embeddings** using the transformer model:

**all-MiniLM-L6-v2**

Each resume is transformed into a vector representation that captures semantic meaning, allowing the system to compare resumes with job descriptions.

Embeddings are stored using **Pickle** to avoid recomputation and improve application performance.

### 3. Hybrid Candidate Ranking Engine

Candidate evaluation is performed using a hybrid scoring system combining rule-based scoring and semantic similarity.

#### Skill Matching

Measures how many required skills appear in the candidate's resume.

skill_score = matched_skills / required_skills

#### Domain Matching

Evaluates whether the candidate's professional domain matches the job domain.

domain_score = 1 if domains match else 0

#### Experience Evaluation

Assesses whether the candidate meets the minimum experience requirement.
experience_score = candidate_experience / required_experience

#### Semantic Similarity

The job description and resume content are converted into embeddings and compared using **cosine similarity**.
semantic_score = cosine_similarity(resume_embedding, job_embedding)`

### Final Candidate Score

The final candidate ranking is calculated using a weighted hybrid score.

final_score =
    0.6 × rule_based_score
  + 0.4 × semantic_similarity

Where:

rule_based_score =
    0.5 × skill_score
  + 0.2 × domain_score
  + 0.3 × experience_score

Candidates are ranked based on the **final score**.

## Web Application

The system provides an interactive recruitment interface using **Streamlit**.

Recruiters can enter:

* Job description
* Required technical skills
* Job domain
* Minimum experience

The system processes the inputs and returns the **top matching candidates ranked by relevance**.

Run the application with:
streamlit run app/app.py


## Example Output

| Candidate    | Role           | Experience | Matched Skills           | Score |
| ------------ | -------------- | ---------- | ------------------------ | ----- |
| candidate1   | Data Scientist | 5          | python, pandas           | 0.89  |
| candidate2   | ML Engineer    | 4          | python, machine learning | 0.86  |

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Sentence Transformers
* Streamlit

Transformer model used for semantic embeddings:
all-MiniLM-L6-v2

## Performance Optimization

To improve runtime efficiency, resume embeddings are precomputed and stored using **Pickle**.

Advantages include:

* Faster application startup
* No repeated embedding computation
* Efficient semantic similarity search

## Potential Applications

This system can be used in:

* Automated resume screening platforms
* AI-powered recruitment tools
* Talent recommendation systems
* Job portal candidate ranking systems
* HR analytics platforms

## Future Enhancements

Potential improvements include:

* Resume PDF parsing pipeline
* Automated skill extraction using Named Entity Recognition
* Vector database integration (FAISS)
* Explainable candidate ranking
* Integration with enterprise ATS systems

## Author

Kunal Kumar
