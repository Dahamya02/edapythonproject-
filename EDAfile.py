import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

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
    sns.regplot(data = new_df,
               x= x_col,
               y= 'Exam_Score',
               line_kws={'color': 'red'},)
    plt.ylabel(f'Exam Score vs {x_col}')
    plt.show()

#Scatterplot using seaborn


#2.Histogram
new_df['Exam_Score'].plot(kind = 'hist',
            title = 'Distribution of exam score'),
plt.xlabel('Exam Score')
plt.show()

#3.Boxplot
new_df.boxplot(column = 'Exam_Score')
plt.title('Box plot of exam score')
plt.show()

new_df.boxplot(column = 'Exam_Score', by = 'Previous_Scores')
plt.title('Box plot compare by previous scores')
plt.ylabel('Exam Score')
plt.show()

#4.barplot
data = new_df['Gender'].value_counts()
x_axis = data.index
y_axis = data

plt.title('Number of students by gender')
plt.xlabel('Gender')
plt.ylabel('Number of students')
plt.bar(x_axis, y_axis, align='center', color='green')
plt.show()

categorical_cols = {'Parental_Involvement',
                    'Access_to_Resources',
                    'Extracurricular_Activities',
                    'Motivation_Level',
                    'Internet_Access',
                    'Family_Income',
                    'School_Type',
                    'Peer_Influence',
                    'Parental_Education_Level',
                    'Gender'}
for col in categorical_cols:
    sns.countplot(data = new_df,x= col, order= new_df[categorical_cols].value_counts().index)
    plt.title(f'Number of student by {col}')
    plt.ylabel('Number of students')

    plt.show()

#5.Pie Chart
data = new_df['Internet_Access'].value_counts()
plt.pie(data,labels = data.index)
plt.title('Pie plot of internet access')
plt.show()

#pie plot loop for each column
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
    plt.pie(data, labels = data.index, autopct = '%1.1f%%')
    plt.title(f'Pie plot of {col}')
    plt.show()