import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import spearmanr
import os

# Set font for Chinese display - Trying Microsoft YaHei which is standard on Windows
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

def perform_kano_analysis(file_path, output_path):
    # 1. Load Data
    dfs = pd.read_html(file_path)
    df = dfs[0]
    df.columns = df.iloc[0]
    df = df[1:]
    
    # 2. Identify satisfaction columns (numbered questions usually 12-58)
    cols = [c for c in df.columns if isinstance(c, str) and '.' in c]
    
    # Identify Overall Satisfaction
    overall_col = "57.满意度"
    if overall_col not in df.columns:
        # Fallback search
        for c in cols:
            if "满意度" in c and "总体" in c:
                overall_col = c
                break
    
    if overall_col not in df.columns:
        print("Warning: Could not find specific overall satisfaction column. Using fallback.")
        overall_col = [c for c in cols if '19' not in c][-1]

    # Explicitly select service satisfaction dimensions (12 to 51 are likely the 5-point scales)
    # We filter for questions that have '12' to '56' or similar range
    service_cols = []
    for c in cols:
        try:
            num = float(c.split('.')[0])
            if 12 <= num <= 56 or 1885 <= num <= 1944:
                service_cols.append(c)
        except:
            continue
            
    # 3. Clean and convert to numeric
    for col in [overall_col] + service_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')
        
    df = df.dropna(subset=[overall_col])
    
    # 4. Calculate coordinates
    analysis_data = []
    overall_values = df[overall_col]
    
    for col in service_cols:
        col_data = df[col].dropna()
        if len(col_data) < 10: continue
        
        # Satisfaction (X)
        mean_sat = col_data.mean()
        
        # Importance (Y) - Correlation with overall
        common_idx = df[col].dropna().index.intersection(overall_values.index)
        if len(common_idx) < 10: continue
        
        corr, p_val = spearmanr(df.loc[common_idx, col], overall_values.loc[common_idx])
        
        # Only include statistically significant or meaningful correlations
        if np.isnan(corr): corr = 0
        
        # Mapping for better display names
        display_name = col.split('.')[-1]
        if len(display_name) > 10:
            display_name = display_name[:10] + '...'
        
        analysis_data.append({
            'Dimension': display_name,
            'Full_Name': col,
            'Satisfaction': mean_sat,
            'Importance': corr
        })
        
    analysis_df = pd.DataFrame(analysis_data)
    
    # 5. Plot
    plt.figure(figsize=(14, 11))
    sns.set_style("whitegrid")
    
    cx = analysis_df['Satisfaction'].mean()
    cy = analysis_df['Importance'].mean()
    
    scatter = sns.scatterplot(data=analysis_df, x='Satisfaction', y='Importance', s=120, color='royalblue', edgecolor='w', alpha=0.7)
    
    # Label significant or edge points to avoid clutter
    for i, row in analysis_df.iterrows():
        # Label points that are further from the center or in Q2
        dist = np.sqrt((row['Satisfaction']-cx)**2 + (row['Importance']-cy)**2)
        if dist > 0.1 or row['Satisfaction'] < cx:
            plt.text(row['Satisfaction']+0.005, row['Importance']+0.005, row['Dimension'], fontsize=10)
        
    plt.axvline(cx, color='red', linestyle='--', linewidth=1.5, alpha=0.8)
    plt.axhline(cy, color='red', linestyle='--', linewidth=1.5, alpha=0.8)
    
    # Quad annotations
    margin_x = (analysis_df['Satisfaction'].max() - analysis_df['Satisfaction'].min()) * 0.05
    margin_y = (analysis_df['Importance'].max() - analysis_df['Importance'].min()) * 0.05
    
    plt.text(analysis_df['Satisfaction'].max(), analysis_df['Importance'].max(), "优势区 (Strengths)\n保持并宣传", color='green', ha='right', va='top', fontsize=12, fontweight='bold')
    plt.text(analysis_df['Satisfaction'].min(), analysis_df['Importance'].max(), "紧迫改进区 (Priority)\n重点资源投入", color='darkred', ha='left', va='top', fontsize=12, fontweight='bold')
    plt.text(analysis_df['Satisfaction'].min(), analysis_df['Importance'].min(), "次要改进区 (Low Priority)\n按优先级优化", color='gray', ha='left', va='bottom', fontsize=12)
    plt.text(analysis_df['Satisfaction'].max(), analysis_df['Importance'].min(), "维持区 (Indifferent)\n避免过度投入", color='blue', ha='right', va='bottom', fontsize=12)
    
    plt.title('住院患者体验四分图分析 (Kano/Importance-Satisfaction Analysis)', fontsize=18, pad=20)
    plt.xlabel('满意度均分 (Performance/Satisfaction Score)', fontsize=14)
    plt.ylabel('重要性 (Spearman Correlation with Overall Rating)', fontsize=14)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    print(f"Chart saved to {output_path}")
    
    analysis_df.to_json("kano_results.json", orient='records', force_ascii=False)

if __name__ == "__main__":
    perform_kano_analysis('d:/住院患者体验评价.xls', 'kano_analysis.png')
