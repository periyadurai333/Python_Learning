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

