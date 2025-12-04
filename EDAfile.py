import pandas as pd
import matplotlib.pyplot as plt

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

#summary statistic
print(new_df.describe())

print(new_df.dtypes)
#searching for duplicates
print(new_df.duplicated())

#finding the relationship between columns (numeric)
corr = df.corr(numeric_only=True)
print(corr)

#plots
#1.Scatterplot
plot1 = (new_df.plot(kind = "scatter",
                  x = 'Exam_Score',
                  y = 'Attendance' ))
plt.show()

#plotting loop
factors_to_plot = ['Hours_Studied',
                   'Attendance',
                   'Sleep_Hours',
                   'Previous_Score',
                   'Tutoring_Sessions',
                   'Physical_Sessions']
x_axis = 'Exam_Score'
for y_col in factors_to_plot:
    new_df.plot(
        kind = 'scatter',
        x = x_axis,
        y = y_col,
        title = f'{x_axis} vs. {y_col}',
    )
    plt.show()

#2.Histogram