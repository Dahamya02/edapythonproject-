import pandas as pd

df = pd.read_csv("D:\Semester Notes\Semester 3\R statistics\R studio docs\StudentPerformanceFactors.csv")
#print first 5 rows
print(df.head(5))
#print last 5 rows
print(df.tail(5))
#print infomation about the data set
print(df.info())
#how many missing values each column has
print(df.isnull().sum())

#new data set without empty cells
new_df = df.dropna()
print(new_df.head(5))
#checking missing values in new data set
print(new_df.isnull().sum())


