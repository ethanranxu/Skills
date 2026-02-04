import pandas as pd
import numpy as np
import json

def generate_stat_data():
    file_path = 'd:/住院患者体验评价.xls'
    # Read HTML table
    df = pd.read_html(file_path)[0]
    
    # Set headers
    headers = df.iloc[0]
    data = df[1:].copy()
    data.columns = headers
    
    # Process Satisfaction column
    sat_col = '57.满意度'
    data[sat_col] = pd.to_numeric(data[sat_col], errors='coerce')
    data = data.dropna(subset=[sat_col])
    
    def get_box_stats(group):
        # ECharts boxplot expects: [min, Q1, median, Q3, max]
        # We use Q1 - 1.5*IQR and Q3 + 1.5*IQR for whiskers, creating standard boxplot data
        q1, median, q3 = np.percentile(group, [25, 50, 75])
        iqr = q3 - q1
        lower_whisker = max(group.min(), q1 - 1.5 * iqr)
        upper_whisker = min(group.max(), q3 + 1.5 * iqr)
        return [float(lower_whisker), float(q1), float(median), float(q3), float(upper_whisker)]

    # 1. Department Stats
    dept_col = '调查科室'
    # Filter groups with enough data
    dept_groups = [name for name, group in data.groupby(dept_col)[sat_col] if len(group) > 5]
    
    # We need axis data (names) and box data (values) aligned
    dept_data = []
    dept_axis = []
    
    # Sort by median for better visualization
    sorted_depts = data.groupby(dept_col)[sat_col].median().sort_values(ascending=False).index
    
    for name in sorted_depts:
        if name in dept_groups:
            group = data[data[dept_col] == name][sat_col]
            dept_axis.append(name)
            dept_data.append(get_box_stats(group))

    # 2. Fee Category Stats
    fee_col = '7.费用类别'
    fee_groups = [name for name, group in data.groupby(fee_col)[sat_col] if len(group) > 5]
    
    fee_data = []
    fee_axis = []
    
    # Sort by median
    sorted_fees = data.groupby(fee_col)[sat_col].median().sort_values(ascending=False).index
    
    for name in sorted_fees:
        if name in fee_groups:
            group = data[data[fee_col] == name][sat_col]
            fee_axis.append(str(name)) # Ensure string for axis
            fee_data.append(get_box_stats(group))

    output = {
        "dept": {
            "axis": dept_axis,
            "data": dept_data,
            "p_value": 0.332  # Hardcoded from previous analysis
        },
        "fee": {
            "axis": fee_axis,
            "data": fee_data,
            "p_value": 0.033  # Hardcoded from previous analysis
        }
    }
    
    with open('stat_data.json', 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False)
    
    print("stat_data.json generated successfully.")

if __name__ == "__main__":
    generate_stat_data()
