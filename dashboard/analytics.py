import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Project ke folder structure ke hisab se path
DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'datasets', 'Training.csv')
STATIC_PATH = os.path.join(os.path.dirname(__file__), '..', 'static')

def load_data():
    """Dataset load karne ke liye function"""
    try:
        return pd.read_csv(DATA_PATH)
    except FileNotFoundError:
        print(f"Error: Dataset not found at {DATA_PATH}")
        return pd.DataFrame()

def disease_distribution():
    """Top 10 diseases ka distribution return karega"""
    df = load_data()
    if df.empty: return {}
    return df['prognosis'].value_counts().head(10).to_dict()

def total_records():
    """Total entries kitni hain dataset mein"""
    df = load_data()
    return len(df)

def total_diseases():
    """Unique diseases kitni hain"""
    df = load_data()
    if df.empty: return 0
    return df['prognosis'].nunique()

def generate_analytics_chart():
    """Dashboard ke liye bar chart image generate karega"""
    df = load_data()
    if df.empty: return
    
    plt.figure(figsize=(10, 6))
    # Dark Theme ke liye style
    plt.style.use('dark_background')
    
    top_diseases = df['prognosis'].value_counts().head(10)
    sns.barplot(x=top_diseases.values, y=top_diseases.index, palette='viridis')
    
    plt.title('Top 10 Predicted Diseases Distribution')
    plt.xlabel('Frequency')
    plt.ylabel('Disease Name')
    
    # Static folder mein save karega taaki HTML me dikh sake
    chart_path = os.path.join(STATIC_PATH, 'analytics_chart.png')
    plt.tight_layout()
    plt.savefig(chart_path)
    plt.close()
    return 'analytics_chart.png'

def get_dashboard_stats():
    """Saare stats ek sath return karega main.py ke liye"""
    return {
        "total_records": total_records(),
        "total_diseases": total_diseases(),
        "top_10": disease_distribution()
    }