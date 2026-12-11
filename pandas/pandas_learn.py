import pandas as pd

data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}

#load data into a DataFrame object:
df_object = pd.DataFrame(data)
df = pd.read_csv('data.csv')
df_json = pd.read_json('data_json.json')

#### Data Exploration #####
print(df) #provides top5 and bootom 5 if df exceeds max_rows
print(df.to_string()) #provides all the rows if df exceeds max_rows also
print(pd.options.display.max_rows)
print(df.head(10)) #provides top 10 rows with header
print(df.tail(10)) #provides bottom 10 rows with header
print(df.info()) #provides info of df like count of rows, header details, memory, non null details
print(df.loc[[0, 1]]) #provides specified location data with headers


#### Data Cleaning #####
#Types - Empty cells, Wrong format, Duplicates, wrong data

## Empty cells ##
'''drops rows with empty cells. By default, the dropna() method returns a new DataFrame, 
and will not change the original, If you want to change the original DataFrame, 
use the inplace = True argument:'''
df.dropna()  #df.dropna(inplace = True)
df.fillna(130) #replaces empty cells with the specified value. Here 130
df.fillna({"calories": 130}) #replaces empty cells with the specified value for each column

'''Replace Using Mean, Median, or Mode
A common way to replace empty cells, is to calculate the mean, median or mode value of the column.
Pandas uses the mean() median() and mode() methods to calculate the respective values for a specified column:'''
x = df["Calories"].mean()
df.fillna({"Calories": x})

x= df["Calories"].median() #median() returns the median/middle value
x=df["Calories"].mode()[0] #mode() returns a list of modes. here we are taking the first mode

## Duplicates ##
print(df.duplicated()) #The duplicated() method returns a Boolean Series, with True values for each duplicated row.
df.drop_duplicates() #The drop_duplicates() method removes the duplicated rows.
df.drop_duplicates(subset = ["Calories"]) #drops duplicates based on Calories column


"""
Pandas is an open-source Python library used for 
data manipulation, analysis and cleaning. 
It provides fast and flexible tools to work 
with tabular data, similar to spreadsheets or SQL tables.

pip install pandas
"""

import pandas as pd
from sqlalchemy import create_engine

# Pandas DataFrame is a two-dimensional data structure with labeled axes
df = pd.DataFrame() 
df1 = pd.DataFrame()
# Pandas series
# When selecting a single column of a pandas DataFrame, the result is a pandas Series
pd.Series([22, 35, 58], name="Age")

data = [
    {"name": "Alice", "address": {"city": "London"}},
    {"name": "Bob", "address": {"city": "Paris"}}
]
sql_query = 'select name from employee'
engine = create_engine('sqlite:///database.db')
value = 'abc'

################# CSV #########################
csv_df = pd.read_csv('data.csv')   #CSV to Dataframe object
csv_df.to_csv('new_data.csv', index=False)      #Converting dataframe to CSV

#Read functionality
n=0
sep=','           #Reads files using a custom separator.
usecols=[]        #Reads only selected columns from a CSV.
nrows=n           #Reads only n rows from a CSV.
skiprows=n        #Skips n number of rows while reading a CSV.
encoding='utf-8'  #Reads a CSV using a specified character encoding
parse_dates=[]    #Converts selected columns into date/time values.

#Write functionality
index=False       #Saves CSV without writing the DataFrame index


################# JSON ##########################
json_df = pd.read_json('data.json')  #JSON to Dataframe object
json_df.to_json('new_data.json')     #Converting dataframe to JSON
nested = pd.json_normalize(data)      #Normalizes nested JSON data

#Read Functionality
orient='records'    #Reads JSON represented as a list of row records.
lines=True          #Reads newline-delimited JSON data.

#Write Functionality
orient='records'    #Writes DataFrame as a JSON array of records.
lines=True          #Writes JSON data with one record per line.
date_format='iso'   #Writes date values in ISO format.
indent=4            #Writes JSON with indentation for readability.


############### SQl ########################
sql = pd.read_sql(sql_query,engine)     #Reads data from a SQL database table into a DataFrame.
sql = pd.read_sql_query(sql_query, engine)    #Reads data from a SQL query into a DataFrame.
sql = pd.read_sql_table('table_name', engine)   #Reads data from a SQL database table into a DataFrame.

# Read sql parameters
params={'name': 'John'}     #Passes parameters to a SQL query for filtering data.
index_col='id'              #Uses a database column as the DataFrame index.
parse_dates=[]              #Converts selected columns into date/time values.
chunksize=n                 #Reads data in chunks of n rows at a time.

#Write SQL
df.to_sql("employees_backup", engine, if_exists="replace", index=False)
if_exists="replace"         #Replaces the existing table with the DataFrame data.
if_exists="fail"            #Fails if the table already exists.
if_exists="append"          #Appends the DataFrame data to the existing table.
index=False                 #Excludes the DataFrame index when writing to the database.
chunksize=n                 #Inserts rows in batches
method='multi'              #Uses multi-row INSERT syntax for faster data insertion.'


################ Data inspection function #####################
df.head(n)          #Returns the first n rows of the DataFrame.
df.tail(n)          #Returns the last n rows of the DataFrame.
df.info()           #Provides a concise summary of the DataFrame including data types and memory usage.
df.describe()       #Generates descriptive statistics of the DataFrame, such as count, mean, standard deviation, minimum, and maximum values.
df.shape            #Returns the dimensions (number of rows and columns) of the DataFrame as a tuple.
df.columns          #Returns the column labels of the DataFrame.
df.dtypes           #Returns the data types of each column in the DataFrame.
df.isnull()         #Returns a boolean DataFrame indicating which values are null (NaN).
df.isna()           #Returns a boolean DataFrame indicating which values are null (NaN).
df.isna().sum()     #Returns the sum of null values for each column in the DataFrame.
df.duplicated()     #Returns a boolean Series indicating which rows are duplicates.
df.loc              #Returns a DataFrame with rows and columns selected by label or boolean indexing.
df.iloc             #Returns a DataFrame with rows and columns selected by integer position.
df["col"]                   #Select one column as a Series
df[["col1", "col2"]]        #Select multiple columns
df["col"].unique()          #Returns unique values
df["col"].nunique()         #Counts unique values
df["col"].value_counts()    #Counts each value
df["col"].value_counts(normalize=True)  #Returns percentages

############## Data Filter & Transformation ######################
df.dropna()                            #Removes rows with missing values (NaN) from the DataFrame.
df.drop(columns=[])                    #Removes specified rows or columns from the DataFrame.
df.drop(index=[0, 1])                  #Removes rows by index
df.drop_duplicates()                   #Removes duplicate rows from the DataFrame.
df.fillna(value)                       #Fills missing values (NaN) with a specified value.
df.query('condition')                  #Filters rows based on a condition or query.
df.sort_values('col',ascending=False)  #Sorts rows based on one or more columns.
df.sort_values(["col", "col1"], ascending=[True, False])
df.astype({'col': 'data_type'})        #Coverts column to specified data types
df.rename(columns={'old': 'new'})      #Renames columns or index labels
df.apply(lambda x: x['col']*2, axis=1) #Applies a function along a specified axis of the DataFrame.
df['col'].map(lambda x: x*2)	       #Applies a function element by element to a Series.
df.groupby('col')	                       #Groups data for aggregation and analysis.
df.agg()	                           #Applies one or more aggregation functions.
df.merge(df)	                       #Combines DataFrames using matching columns.
df.join(df)	                           #Joins DataFrames using their indexes.
pd.concat([df, df1])	               #Combines DataFrames vertically or horizontally.
df.melt()	                           #Reshapes data from wide format to long format.
df.pivot(index='id',columns='fullname',
          values='name')	           #Reshapes data from long format to wide format.
df.insert(1, "department", "IT")       #Inserts a column at a specific position
df.pop("temporary_column")             #Removes and returns a column
df.replace({"London": "UK"})           #Replaces values
df.clip(lower=0, upper=100)            #Restricts values to a range
df = df.assign(
    annual_salary=df["monthly_salary"] * 12,
    is_manager=df["job_title"].eq("Manager")
)
axis=1  # Column 
axis=0  # Row

## Merging
result = col.merge(
    col1,
    on="department_id",
    how="left",
    validate="many_to_one",
    indicator=True
)

#inner   Matching rows only
#left    All rows from the left DataFrame
#right   All rows from the right DataFrame
#outer   All rows from both DataFrames
#cross   Cartesian product


## String Operation
df["name"] = df["name"].str.strip()
df["name"] = df["name"].str.lower()
df["name"] = df["name"].str.upper()
df["email"].str.contains("@", na=False)
df["name"].str.startswith("A", na=False)
df["full_name"].str.split(" ", expand=True)
df["phone"].str.replace("-", "", regex=False)
df["text"].str.len()


## Date Operations
df["joining_date"] = pd.to_datetime(
    df["joining_date"],
    errors="coerce"
)

df["year"] = df["joining_date"].dt.year
df["month"] = df["joining_date"].dt.month
df["month_name"] = df["joining_date"].dt.month_name()
df["day_name"] = df["joining_date"].dt.day_name()
df["days_since_joining"] = (
    pd.Timestamp.today() - df["joining_date"]
).dt.days


## Duplicate operations
df.duplicated().sum()
df.duplicated(subset=["email"]).sum()
df.drop_duplicates(subset=["email"], keep="first")
df["salary"].between(20000, 200000).all()
df["department"].isin(["IT", "HR", "Sales"])
df["employee_id"].is_unique

## Excel Operations
df = pd.read_excel("employees.xlsx")
df.to_excel("output.xlsx", index=False)

## html table read
df = pd.read_html("https://example.com/table.html")[0]


######Learning Orders
# .loc[], .iloc[], column selection, and assignment
# isna(), fillna(), and dropna()
# groupby(), agg(), and transform()
# merge(), join(), and concat()
# .str string operations
# pd.to_datetime() and .dt
# value_counts(), unique(), and nunique()
# pivot_table() and melt()
# Large-file processing with chunksize
# Excel and Parquet input/output
