from flask import Flask, request, jsonify
from flask_cors import CORS
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

app = Flask(__name__)
CORS(app)

# -------------------------------
# HOME ROUTE (FIXES 404 ERROR)
# -------------------------------
@app.route("/")
def home():
    return "AI Resume Analyzer Backend is Running Successfully"

# -------------------------------
# ML JOB ROLE PROFILES (NO DATASET)
# -------------------------------
job_profiles = {
    "Data Analyst": "python sql excel powerbi statistics data analysis",
    "Software Engineer": "java python dsa oop algorithms problem solving",
    "Machine Learning Engineer": "python machine learning deep learning ai tensorflow",
    "Web Developer": "html css javascript react node frontend backend",
    "Cyber Security Analyst": "network security cryptography ethical hacking"
}

# -------------------------------
# ML MODEL INITIALIZATION
# -------------------------------
vectorizer = TfidfVectorizer()
job_vectors = vectorizer.fit_transform(job_profiles.values())

# -------------------------------
# RESUME ANALYSIS API
# -------------------------------
@app.route("/analyze_resume", methods=["POST"])
def analyze_resume():
    data = request.json

    user_vector = vectorizer.transform([data["skills"]])
    similarity_scores = cosine_similarity(user_vector, job_vectors)

    best_match_index = similarity_scores.argmax()
    predicted_role = list(job_profiles.keys())[best_match_index]
    ats_score = round(similarity_scores[0][best_match_index] * 100, 2)

    resume_output = f"""
    Resume Summary
    -------------------------
    Name: {data['name']}
    Email: {data['email']}

    Predicted Job Role:
    {predicted_role}

    ATS Compatibility Score:
    {ats_score}%

    Skills:
    {data['skills']}

    Education:
    {data['education']}

    Projects:
    {data['projects']}
    """

    return jsonify({
        "predicted_role": predicted_role,
        "ats_score": ats_score,
        "resume": resume_output
    })

# -------------------------------
# APPLICATION START
# -------------------------------
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)