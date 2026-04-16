# -----------------------------
# Skills & Roles Database
# -----------------------------
skills_db = [
    "python", "machine learning", "deep learning",
    "nlp", "data analysis", "sql",
    "tensorflow", "pandas", "numpy", "statistics",
    "data visualization"
]

roles = {
    "Data Scientist": ["python", "machine learning", "statistics", "pandas", "numpy", "data visualization"],
    "ML Engineer": ["python", "machine learning", "deep learning", "tensorflow", "nlp"],
    "Data Analyst": ["python", "sql", "data analysis", "pandas", "data visualization"]
}

# -----------------------------
# Logic Functions
# -----------------------------
def extract_skills(text):
    text = text.lower()
    found_skills = [skill for skill in skills_db if skill in text]
    return list(set(found_skills))

def skill_gap(user_skills, role):
    role_skills = roles[role]
    matched = [skill for skill in user_skills if skill in role_skills]
    missing = [skill for skill in role_skills if skill not in user_skills]
    match_percentage = (len(matched) / len(role_skills)) * 100 if role_skills else 0
    return missing, round(match_percentage, 2)

# -----------------------------
# Execution
# -----------------------------
print("--- AI Career & Skill Path Generator ---")

# 1. Get Resume Text
print("\nPaste your resume text below:")
user_input = input("> ")
user_skills = extract_skills(user_input)

# 2. Get Role with Error Handling
available_roles_lower = {k.lower(): k for k in roles.keys()}

while True:
    print("\nAvailable Roles:", ", ".join(roles.keys()))
    choice = input("Enter the role you want: ").strip().lower()

    if choice in available_roles_lower:
        selected_role = available_roles_lower[choice] # Gets the correct casing (e.g., 'ML Engineer')
        break
    else:
        print(f"ERROR: '{choice}' is not in our database. Please try again!")

# 3. Process ResultsS
missing, score = skill_gap(user_skills, selected_role)

print(f"\n--- Results for {selected_role} ---")
print(f"Extracted Skills: {', '.join(user_skills) if user_skills else 'None detected'}")
print(f"Match Score: {score}%")

if missing:
    print(f"Missing Skills: {', '.join(missing)}")
    print("\n--- ROADMAP ---")
    for i, skill in enumerate(missing):
        print(f"Step {i+1}: Master {skill.upper()}")
else:
    print("Congratulations! You have all the skills for this role.")