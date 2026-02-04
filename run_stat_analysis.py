import pandas as pd
import numpy as np
from scipy import stats
from statsmodels.stats.multicomp import pairwise_tukeyhsd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set font for Chinese characters
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'sans-serif']
plt.rcParams['axes.unicode_minus'] = False

def run_stats():
    # Load data
    file_path = 'd:/住院患者体验评价.xls'
    df = pd.read_html(file_path)[0]
    
    # Identify headers and data
    headers = df.iloc[0]
    data = df[1:].copy()
    data.columns = headers
    
    # Satisfaction metric: 57.满意度
    sat_col = '57.满意度'
    data[sat_col] = pd.to_numeric(data[sat_col], errors='coerce')
    data = data.dropna(subset=[sat_col])
    
    # Grouping variables
    dept_col = '调查科室'
    fee_col = '7.费用类别'
    
    # Mapping for Fee Type (Patient Type) - Based on common hospital codes if applicable, 
    # but here we use the raw categories as they are distinct.
    # Grouping small categories into 'Others' if necessary, but ANOVA handles it.
    
    results = {}
    
    # 1. ANOVA by Department
    depts = [group for name, group in data.groupby(dept_col)[sat_col] if len(group) > 5]
    f_stat, p_val = stats.f_oneway(*depts)
    results['Dept_ANOVA'] = {'F': float(f_stat), 'p': float(p_val)}
    
    # 2. ANOVA by Patient Type (Fee Category)
    fees = [group for name, group in data.groupby(fee_col)[sat_col] if len(group) > 5]
    f_stat_fee, p_val_fee = stats.f_oneway(*fees)
    results['Fee_ANOVA'] = {'F': float(f_stat_fee), 'p': float(p_val_fee)}
    
    # Visualizations
    plt.figure(figsize=(15, 12))
    
    # Subplot 1: Dept Boxplot
    plt.subplot(2, 1, 1)
    order = data.groupby(dept_col)[sat_col].median().sort_values(ascending=False).index
    sns.boxplot(x=dept_col, y=sat_col, data=data, order=order, hue=dept_col, palette='Set3', legend=False)
    plt.title(f'各科室患者满意度分布 (ANOVA F={f_stat:.2f}, p={p_val:.4f})')
    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    # Subplot 2: Fee Type Boxplot
    plt.subplot(2, 1, 2)
    sns.boxplot(x=fee_col, y=sat_col, data=data, hue=fee_col, palette='Pastel1', legend=False)
    plt.title(f'不同费用类别满意度分布 (ANOVA F={f_stat_fee:.2f}, p={p_val_fee:.4f})')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    plt.tight_layout()
    plt.savefig('stat_comparison.png', dpi=300)
    plt.close()
    
    # Post-hoc for Fee Category (Significant)
    if p_val_fee < 0.05:
        # Filter to groups with > 5 samples for Tukey
        mask = data.groupby(fee_col)[sat_col].transform('count') > 5
        tukey_fee = pairwise_tukeyhsd(endog=data.loc[mask, sat_col], groups=data.loc[mask, fee_col], alpha=0.05)
        with open('tukey_results_fee.txt', 'w', encoding='utf-8') as f:
            f.write(str(tukey_fee))
            
    return results

if __name__ == "__main__":
    res = run_stats()
    print("Statistical Results:", res)
