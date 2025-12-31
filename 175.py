# https://leetcode.com/problems/combine-two-tables/description/?envType=problem-list-v2&envId=vfu9x62e

import pandas as pd

def combine_two_tables(person: pd.DataFrame, address: pd.DataFrame) -> pd.DataFrame:
    temp = pd.merge(person, address, how='left')
    return temp[['firstName', 'lastName', 'city', 'state']]