"""Practical 14: University elective course advisory system."""

COURSES = {
    "Artificial Intelligence": {"interests": {"ai", "python", "problem solving"}, "skills": {"python", "logic"}},
    "Web Development": {"interests": {"web", "design", "frontend"}, "skills": {"html", "css", "javascript"}},
    "Data Science": {"interests": {"data", "statistics", "ai"}, "skills": {"python", "math"}},
    "Cyber Security": {"interests": {"security", "network", "ethical hacking"}, "skills": {"networking", "linux"}},
    "Mobile App Development": {"interests": {"mobile", "apps", "design"}, "skills": {"java", "programming"}},
}

def recommend(interests, skills):
    interests, skills = set(interests), set(skills)
    ranked = []
    for course, info in COURSES.items():
        interest_match = len(interests & info["interests"])
        skill_match = len(skills & info["skills"])
        score = 2 * interest_match + skill_match
        ranked.append((score, course, interest_match, skill_match))
    return sorted(ranked, reverse=True)

def main():
    print("University Course Advisory")
    interests = input("Enter interests (comma-separated, e.g. ai,python,data): ").lower().split(",")
    skills = input("Enter skills (comma-separated, e.g. python,math): ").lower().split(",")
    results = recommend([x.strip() for x in interests], [x.strip() for x in skills])
    print("\nRecommended electives:")
    for score, course, im, sm in results:
        if score:
            print(f"{course}: score={score} (interest matches={im}, skill matches={sm})")
    if not any(row[0] for row in results):
        print("No direct match. Explore the listed courses and their prerequisites.")
if __name__ == "__main__":
    main()
