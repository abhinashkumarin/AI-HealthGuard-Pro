# recommender/hybrid.py
from recommender.content_based import recommend_medicine_by_disease
from recommender.collaborative import collaborative_medicine_recommendation

def hybrid_medicine_recommendation(disease, user_history):
    """
    Dono logics ko combine karke final unique list return karta hai.
    """
    # 1. Current predicted disease ki medicines
    content_meds = recommend_medicine_by_disease(disease)
    
    # 2. User ki history ke basis par extra medicines
    collab_meds = collaborative_medicine_recommendation(user_history)

    # Merge + Remove Duplicates using set
    return list(set(content_meds + collab_meds))