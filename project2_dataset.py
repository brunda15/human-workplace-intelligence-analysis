import pandas as pd
import numpy as np

np.random.seed(42)
n = 300

employee_types = (
    ["Struggling"] * 120 +
    ["Average"] * 120 +
    ["High_Potential"] * 60
)

np.random.shuffle(employee_types)

data = []

def clamp(x):
    return max(1, min(10, round(x)))

for emp in employee_types:

    if emp == "Struggling":
        base = np.random.normal(3.5, 1.2)
    elif emp == "Average":
        base = np.random.normal(6, 1.0)
    else:
        base = np.random.normal(8.5, 0.8)

    skill_fit = clamp(base + np.random.normal(0,1))
    learning_agility = clamp(base + np.random.normal(0.5,1))
    adaptability = clamp(base + np.random.normal(0.3,1))
    career_clarity = clamp(base + np.random.normal(-0.2,1))
    initiative_level = clamp(base + np.random.normal(0.2,1))

    purpose_alignment = clamp(base + np.random.normal(-0.3,1))
    authenticity_score = clamp((purpose_alignment + initiative_level)/2 + np.random.normal(0,1))
    motivation_level = clamp((purpose_alignment + authenticity_score)/2 + np.random.normal(0,1))

    sleep_quality = clamp(base + np.random.normal(0,1))
    focus_control = clamp((sleep_quality + motivation_level)/2 + np.random.normal(0,1))
    discipline_consistency = clamp((focus_control + initiative_level)/2 + np.random.normal(0,1))
    skill_depth = clamp((discipline_consistency + career_clarity)/2 + np.random.normal(0,1))

    manager_support = clamp(base + np.random.normal(0,1))
    recognition = clamp((manager_support + initiative_level)/2 + np.random.normal(0,1))
    team_belonging = clamp((manager_support + recognition)/2 + np.random.normal(0,1))
    role_fit = clamp((skill_fit + purpose_alignment)/2 + np.random.normal(0,1))
    growth_opportunity = clamp((manager_support + learning_agility)/2 + np.random.normal(0,1))
    leadership_trust = clamp((manager_support + team_belonging)/2 + np.random.normal(0,1))

    self_confidence_index = clamp((authenticity_score + skill_fit)/2 + np.random.normal(0,1))
    financial_stability = clamp(base + np.random.normal(0,1))
    emotional_stability = clamp((self_confidence_index + financial_stability)/2 + np.random.normal(0,1))
    stress_resilience = clamp((sleep_quality + emotional_stability)/2 + np.random.normal(0,1))
    creativity_utilization = clamp((purpose_alignment + self_confidence_index)/2 + np.random.normal(0,1))

    employee_effectiveness = clamp(
        (skill_fit + motivation_level + focus_control + role_fit + discipline_consistency)/5
        + np.random.normal(0,1)
    )

    burnout_resistance = clamp(
        (stress_resilience + emotional_stability + sleep_quality + purpose_alignment + manager_support)/5
        + np.random.normal(0,1)
    )

    training_readiness = clamp(
        (learning_agility + adaptability + initiative_level + discipline_consistency)/4
        + np.random.normal(0,1)
    )

    leadership_potential = clamp(
        (initiative_level + emotional_stability + recognition + team_belonging + creativity_utilization)/5
        + np.random.normal(0,1)
    )

    row = [
        emp,
        skill_fit, learning_agility, adaptability, career_clarity, initiative_level,
        stress_resilience, emotional_stability, motivation_level, purpose_alignment, authenticity_score,
        focus_control, discipline_consistency, sleep_quality, skill_depth,
        manager_support, recognition, team_belonging, role_fit, growth_opportunity, leadership_trust,
        creativity_utilization, self_confidence_index, financial_stability,
        employee_effectiveness, burnout_resistance, training_readiness, leadership_potential
    ]

    data.append(row)

columns = [
    "Employee_Type",
    "Skill_Fit", "Learning_Agility", "Adaptability", "Career_Clarity", "Initiative_Level",
    "Stress_Resilience", "Emotional_Stability", "Motivation_Level", "Purpose_Alignment", "Authenticity_Score",
    "Focus_Control", "Discipline_Consistency", "Sleep_Quality", "Skill_Depth",
    "Manager_Support", "Recognition", "Team_Belonging", "Role_Fit", "Growth_Opportunity", "Leadership_Trust",
    "Creativity_Utilization", "Self_Confidence_Index", "Financial_Stability",
    "Employee_Effectiveness", "Burnout_Resistance", "Training_Readiness", "Leadership_Potential"
]

df = pd.DataFrame(data, columns=columns)

df.to_csv("human_workplace_intelligence.csv", index=False)

print("Dataset created successfully!")
print(df.head())