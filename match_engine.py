def jaccard_similarity(applicant_skills, required_skills):
    set_app = set(applicant_skills)
    set_req = set(required_skills)
    intersection = len(set_app & set_req)
    union = len(set_app | set_req)
    return intersection / union if union > 0 else 0

def calculate_match_score(applicant, internship):
    skill_score = jaccard_similarity(applicant['skills'], internship['skills_required'])
    education_score = 1 if internship['qualification_req'] in applicant['education'].get('degree', '') else 0
    location_score = 1 if internship['location'] in applicant['location_pref'] else 0
    fairness_boost = applicant.get('fairness_boost', 0)
    
    final_score = 0.4*skill_score + 0.2*education_score + 0.15*location_score + 0.15*fairness_boost
    return final_score
