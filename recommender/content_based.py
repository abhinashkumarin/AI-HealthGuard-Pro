# recommender/content_based.py
import pandas as pd
import os
import ast

def recommend_medicine_by_disease(disease):
    """
    Exact medicines from datasets/medications.csv
    """
    try:
        # Path setup
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        med_path = os.path.join(base_dir, 'datasets', 'medications.csv')
        
        med_df = pd.read_csv(med_path)
        meds = med_df[med_df['Disease'] == disease]['Medication'].values
        
        if len(meds) > 0:
            raw_meds = meds[0]
            if isinstance(raw_meds, str) and raw_meds.startswith('['):
                return ast.literal_eval(raw_meds)
            return [m.strip() for m in raw_meds.split(',')]
        return []
    except Exception as e:
        print(f"Content-based error: {e}")
        return []