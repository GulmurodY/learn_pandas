import pandas as pd

def find_employees(employee: pd.DataFrame) -> pd.DataFrame:
    df = employee.merge(
        right=employee, 
        how='inner', 
        left_on='managerId', 
        right_on='id', 
        suffixes=['', '_manager'])
    
    df = df[df['salary'] > df['salary_manager']]['name']
    return pd.DataFrame({'Employee': df})
