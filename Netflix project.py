import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("C:/Users/arsha/Desktop/New folder/netflix_data.csv", lineterminator= '\n')

#chaning The date formate from object to int
df['Release_Date'] = pd.to_datetime(df['Release_Date'])
print(df['Release_Date'].dtypes)

df['Release_Date'] = df['Release_Date'].dt.year
print(df['Release_Date'].dtypes)

#Dropping the coloumns which are unwanted for the analysis
col = ['Overview','Original_Language','Poster_Url']
df.drop(col, axis = 1, inplace = True)
print(df.columns)

#Categorizing Vote_Average column 
def Categorize_col(df, col, labels):
    edges = [df[col].describe()['min'],
             df[col].describe()['25%'],
             df[col].describe()['50%'],
             df[col].describe()['75%'],
             df[col].describe()['max']]

    df[col] = pd.cut(df[col], edges, labels = labels, duplicates= "drop")
    return df
labels = ['not_popular','below_avg', 'average','popular']
Categorize_col(df,'Vote_Average', labels)
df['Vote_Average'].unique()
#To check how many movies are avg,below avg and popular
print(df['Vote_Average'].value_counts())

#To Remove the Dublicates and Null valuses 
df.dropna(inplace= True)
print(df.isna().sum())

#Removing the White Spaces and spliting the genres into a list and then explode our data frame to have only one genre per row for each movie
df['Genre'] = df['Genre'].str.split(', ') 
df = df.explode('Genre').reset_index(drop = True)

#casting column into category
df['Genre'] = df['Genre'].astype('category')
df['Genre'].dtypes

#print(df.describe())
#print(df.info())
#print(df.duplicated().sum())
print(df.head())

#Data Visualization
sns.set_style('whitegrid')
#what is the most frequent genre of movies released on netflix?
print(df['Genre'].describe())

sns.catplot(y ='Genre', data = df, kind = 'count', order = df['Genre'].value_counts().index)
plt.title('Genre column distribution')
plt.show()

#Which has the highest votes in vote avg column

sns.catplot(y ='Vote_Average', data = df, kind = 'count', order = df['Vote_Average'].value_counts().index)
plt.title('Votes Distribution')
plt.show()

#Movies that got higest popularity and its genre

Hig = df[df['Popularity'] == df['Popularity'].max()]
print(Hig)

#Movies that has Lowest popularity and its gener

low = df[df['Popularity'] == df['Popularity'].min()]
print(low)

# Year of most filmed movies

df['Release_Date'].hist()
plt.title('Filmed Movies')
plt.xlabel('Movies Filmed Year')
plt.ylabel('Number of Movies Filmed')
plt.show()
