# recommender/collaborative.py

def collaborative_medicine_recommendation(user_disease_history):
    """
    Rule-based collaborative filtering (No scikit-surprise required)
    User ki purani history ke basis par extra medicines suggest karta hai.
    """
    disease_medicine_map = {
        "Diabetes ": ["Metformin", "Insulin"],
        "Hypertension ": ["Amlodipine", "Losartan"],
        "Migraine": ["Sumatriptan", "Ibuprofen"],
        "Common Cold": ["Paracetamol", "Cetirizine"],
        "Malaria": ["Chloroquine", "Artemisinin"],
        "Dengue": ["Paracetamol", "ORS"],
        "Typhoid": ["Ciprofloxacin", "Ceftriaxone"],
        "Arthritis": ["Naproxen", "Ibuprofen"]
    }

    recommended = set()

    for disease in user_disease_history:
        if disease in disease_medicine_map:
            recommended.update(disease_medicine_map[disease])

    return list(recommended)