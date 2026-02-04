import pandas as pd
import json

try:
    dfs = pd.read_html('d:/住院患者体验评价.xls')
    df = dfs[0]
    df.columns = df.iloc[0]
    df = df[1:]
    
    # Filter columns that look like questions (usually have a number or a question mark)
    questions = [c for c in df.columns if isinstance(c, str) and ('.' in c or '？' in c)]
    
    print("Potential Questions:")
    for i, q in enumerate(questions):
        print(f"{i}: {q}")
        
    # Look for overall satisfaction
    overall_keywords = ["满意度", "总分", "总体", "全面评价", "分值"]
    potential_overall = [q for q in questions if any(k in q for k in overall_keywords)]
    
    print("\nPotential Overall Satisfaction Metrics:")
    for i, q in enumerate(potential_overall):
        print(f"{i}: {q}")
        
    # Show value distribution for first 5 questions to understand scale
    print("\nSample Values (First 5 questions):")
    for q in questions[:5]:
        print(f"{q}: {df[q].dropna().unique()[:10]}")
        
except Exception as e:
    print(f"Error: {e}")
