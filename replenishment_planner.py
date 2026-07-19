# Google Colab Notebook Link: https://colab.research.google.com/drive/1tQWkVrnmNqldSWHVKvHSFLney9NTok08#scrollTo=CvX71nSLedTw
# AI use is expected. Focus is on our ability to iterate fast by using this tool as an enabler.

import pandas as pd
import numpy as np
import sqlite3

df = pd.read_csv('assignment_data.csv')

cols_to_clean = ['current_inventory', 'orderedquantity', 'max_drr', 'case_size', 'max_allocated_space', 'cp', 'deadweight', 'inv_norm', 'current_vendor_mov']
for col in cols_to_clean:
    df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

def calculate_replenishment(row):
    drr = row['max_drr']
    case_size = row['case_size'] if row['case_size'] > 0 else 1
    max_space = row['max_allocated_space']
    curr_inv = row['current_inventory']
    ordered = row['orderedquantity']
    inv_norm = row['inv_norm']
    
    net_position = curr_inv + ordered
    target_stock = inv_norm * drr
    suggestion_units = max(0, target_stock - net_position)
    
    if suggestion_units == 0:
        return 0, 0
    
    cases = np.ceil(suggestion_units / case_size)
    suggestion_units = cases * case_size
    
    available_space = max(0, max_space - curr_inv)
    if suggestion_units > available_space:
        cases = np.floor(available_space / case_size)
        suggestion_units = cases * case_size
        
    return int(suggestion_units), int(suggestion_units / case_size)

res = df.apply(calculate_replenishment, axis=1)
df['final_suggestion'] = [r[0] for r in res]
df['final_cases_suggestion'] = [r[1] for r in res]
df['final_value'] = df['final_suggestion'] * df['cp']
df['final_tonnage'] = (df['final_suggestion'] * df['deadweight']) / 1000.0

df['final_days_of_inventory'] = np.where(
    df['max_drr'] > 0,
    (df['current_inventory'] + df['orderedquantity'] + df['final_suggestion']) / df['max_drr'],
    0
).round().astype(int)

vendor_totals = df.groupby('vendor_id').agg(
    vendor_total_value=('final_value', 'sum'),
    vendor_total_cases=('final_cases_suggestion', 'sum')
).reset_index()

df = df.merge(vendor_totals, on='vendor_id', how='left')

def check_mov(row):
    criteria = row['minimum_order_criteria']
    mov = row['current_vendor_mov']
    if mov <= 0:
        return 'PASS'
    if criteria == 'VALUE':
        return 'PASS' if row['vendor_total_value'] >= mov else 'FAIL'
    elif criteria == 'CASES':
        return 'PASS' if row['vendor_total_cases'] >= mov else 'FAIL'
    return 'PASS'

df['mov_check'] = df.apply(check_mov, axis=1)
df = df.drop(columns=['vendor_total_value', 'vendor_total_cases'])
df.to_csv('assignment_data_output.csv', index=False)

conn = sqlite3.connect('replenishment.db')
df.to_sql('replenishment_data', conn, if_exists='replace', index=False)
conn.close()
print("Execution complete! Outputs generated successfully.")
