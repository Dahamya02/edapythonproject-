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
                  x = 'Attendance',
                  y = 'Exam_Score' ))
plt.show()

x = new_df['Physical_Activity'],
y = new_df['Exam_Score'],
plt.scatter(x,y,color ='pink')
plt.xlabel('physical Activity')
plt.ylabel('Exam Score')
plt.show()

#plotting loop
factors_to_plot = ['Hours_Studied',
                   'Attendance',
                   'Sleep_Hours',
                   'Previous_Scores',
                   'Tutoring_Sessions',
                   'Physical_Activity']
y_axis = 'Exam_Score'
for x_col in factors_to_plot:
    new_df.plot(
        kind = 'scatter',
        x = x_col,
        y = 'Exam_Score',
        title = f'{'Exam_Score'} vs. {x_col}',
    )
    plt.xlabel(x_col)
    plt.ylabel('Exam Score')
    plt.show()

#2.Histogram
new_df['Exam_Score'].plot(kind = 'hist',
            title = 'Distribution of exam score'),
plt.xlabel('Exam Score')
plt.show()
#%%
#3.Bar plot
data = new_df['Gender'].value_counts()
x_axis = data.index
y_axis = data

#3.Boxplot
new_df.boxplot(column = 'Exam_Score')
plt.title('Box plot of exam score')
plt.show()

new_df.boxplot(column = 'Exam_Score', by = 'Previous_Scores')
plt.title('Box plot compare by previous scores')
plt.ylabel('Exam Score')
plt.show()

#4.barplot
plt.title('Number of students by gender')
plt.xlabel('Gender')
plt.ylabel('Number of students')
plt.bar(x_axis, y_axis, align='center', color='green')
plt.show()

categorical_cols = ['Parental_Involvement',
                    'Access_to_Resources',
                    'Extracurricular_Activities',
                    'Motivation_Level',
                    'Internet_Access',
                    'Family_Income',
                    'School_Type',
                    'Peer_Influence',
                    'Parental_Education_Level',
                    'Gender'  ]
for col in categorical_cols:
    data = new_df[col].value_counts()

    x_axis = data.index
    y_axis = data

    plt.bar(x_axis, y_axis, color = 'skyblue')
    plt.title(f'Number of student by {col}')
    plt.xlabel(col)
    plt.ylabel('Number of students')

    plt.show()

