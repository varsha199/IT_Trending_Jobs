import pandas as pd
import re

#load_data 
def load_data(df):
    return pd.read_csv(df)
    
#data_cleaning functions
#dropping columns that is not useful for my analysis
def drop_columns(df, columns_to_drop):
    return df.drop(columns= columns_to_drop, errors='ignore')




#filling NaN  on columns ("location, schedule_type, work_from_home")

def fill_null(df, fill_values=None, drop_subset=None):
    if drop_subset is not None:
        df = df.dropna(subset=drop_subset)

    if fill_values is not None:
        for column, value in fill_values.items():
            if column in df.columns:
                df[column] = df[column].fillna(value)

    return df

# drop function for any substring
def drop_rows_with_substring(df, column, substring):
    return df[~df[column].str.contains(substring, na=False)]

# column names to snake case
def to_snake(list_of_cols):
    return [re.sub(r'(?<!^)(?=[A-Z])', '_', col_name).replace(" ", "_").replace("-", "_").lower() for col_name in list_of_cols]

# return the top 5 locations from dataframe
def get_top_locations(df, location_column='location', top_n=5):
    location_counts = df[location_column].value_counts().reset_index()
    location_counts.columns = ['City', 'Job_Postings']
    return location_counts.head(top_n)

#returns the average salary role wise
def map_role(title):
    title = str(title).lower()
    if 'junior' in title or 'entry' in title or 'Jr.' in title:
        return 'Junior Dev'
    elif 'senior' in title or 'Sr.' in title:
        return 'Senior Engg'
    elif 'lead' in title or 'manager' in title:
        return 'Lead/Manager'
    else:
        return 'Mid-Level Engg'