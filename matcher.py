from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd
from data import associates, projects

def match_resources(associates, projects):
    results = {}

    for project in projects:
        project_name = project["name"]
        required_skills = set(skill.lower() for skill in project["skills"])

        project_results = []

        for associate in associates:
            associate_name = associate["name"]
            associate_skills = set(skill.lower() for skill in associate["skills"])

            matched_skills = required_skills.intersection(associate_skills)
            score = len(matched_skills)
            total = len(required_skills)

            fit_percent = round((score / total) * 100, 1) if total > 0 else 0

            explanation = f"Matched {len(matched_skills)}/{total} skills → {', '.join(matched_skills) if matched_skills else 'None'}"

            project_results.append({
                "Associate": associate_name,
                "Fit %": fit_percent,
                "Explanation": explanation
            })

        # Sort best → worst
        project_results = sorted(project_results, key=lambda x: x["Fit %"], reverse=True)
        results[project_name] = project_results

    return results