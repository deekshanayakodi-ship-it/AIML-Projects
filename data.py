# data.py

diseases = [
    "Common Cold","Flu","COVID-19","Malaria","Dengue",
    "Typhoid","Asthma","Migraine","Diabetes","Hypertension"
]

symptoms_list = [
    "fever","cough","cold","headache","vomiting","fatigue",
    "breathing difficulty","joint pain","body pain","sore throat",
    "chills","nausea","sweating","sneezing","frequent urination",
    "thirst","dizziness"
]

dataset = {
    "Common Cold": ["cold","cough","sore throat","sneezing","fatigue"],
    "Flu": ["fever","cold","body pain","cough","vomiting"],
    "COVID-19": ["fever","cough","breathing difficulty","fatigue","sore throat"],
    "Malaria": ["fever","chills","sweating","body pain","headache"],
    "Dengue": ["fever","joint pain","vomiting","fatigue","body pain"],
    "Typhoid": ["fever","headache","fatigue","nausea","body pain"],
    "Asthma": ["breathing difficulty","cough","fatigue"],
    "Migraine": ["headache","nausea","vomiting"],
    "Diabetes": ["fatigue","frequent urination","thirst"],
    "Hypertension": ["headache","fatigue","dizziness"]
}

medicine = {
    "Common Cold": ["Cetirizine","Paracetamol","Cough Syrup","Rest"],
    "Flu": ["Paracetamol","Oseltamivir (if prescribed)","Hydration"],
    "COVID-19": ["Paracetamol","Antivirals (if prescribed)","Oxygen therapy as needed"],
    "Malaria": ["Artemisinin-based therapy (prescribed)","Chloroquine (where applicable)"],
    "Dengue": ["Paracetamol","Hydration","Rest"],
    "Typhoid": ["Cefixime","Azithromycin","Hydration"],
    "Asthma": ["Salbutamol inhaler","Inhaled corticosteroids (as prescribed)"],
    "Migraine": ["Ibuprofen","Sumatriptan (if prescribed)"],
    "Diabetes": ["Metformin","Insulin (per doctor)"],
    "Hypertension": ["Amlodipine","Losartan"]
}
