import numpy as np
import pandas as pd

# 1)Load the dataset and display its shape, columns, and data types.

df = pd.read_csv(r"task.csv")
print(df.head(),df.shape,df.dtypes,df.columns)

# 2)Calculate the percentage of missing values for each column.

df['per'] = (df.isnull().sum())/len(df)*100
print(df['per'])

# 3)Identify columns containing mixed data types.

df['user_id'].fillna('NaN')
df['user_id'] = df['user_id'].apply(lambda x: x.upper() if isinstance(x, str) else x)
print(df)

# 4)Clean user_id by replacing empty strings with NaN and converting values to uppercase.

df.apply(lambda col: col.map(type).nunique())

# 5)Convert age to numeric and replace invalid values (negative or >100) with NaN.

df['age'] = pd.to_numeric(df['age'], errors="coerce")
df.loc[(df['age']<0) | (df['age']>100),'age']= np.nan

# 6)Clean salary by removing currency symbols and converting it to numeric.

df['salary']=(df['salary'].astype(str).str.replace("₹","",regex=False).replace("N/A",np.nan))

# 7)Convert join_date into datetime format handling multiple date formats.

df['join_date'] = pd.to_datetime(df['join_date'],errors='coerce',dayfirst=True)
print(df['join_date'])

# 8)Extract joining_year from the cleaned join_date.

df['joining_year']=df['join_date'].dt.year

# 9)Standardize department values by trimming spaces and converting to uppercase.

df['department']= df['department'].str.strip().str.upper()

# 10)Normalize city names to a consistent case and spelling.

df['city'] = df['city'].str.upper()
print(df)

# 11)Convert performance_score into numeric by mapping text values to numbers.

txt= {'poor':0,'excellent':1}
df['performance_score']= df['performance_score'].replace(txt)

# 12)Clean experience_years by converting text values to numeric and removing negatives.

txt = {'five':5}
df['experience_years'] = df['experience_years'].replace(txt)
df['experience_years'] = pd.to_numeric(df['experience_years'],errors='coerce')
df.loc[(df['experience_years']<0),'experience_years']=np.nan

# 13)Convert is_active values (yes/no/True/False) into boolean format.

txt = {'yes': True , 'no': False}
df['is_active']= df['is_active'].replace(txt)
df['is_active'] = df['is_active'].astype("bool")

# 14)Identify and remove duplicate records based on user_id.

df=df.drop_duplicates(subset="user_id")
txt = {'nan' : np.nan}
df= df.replace(txt)
print(df)

# 15)Create a clean final DataFrame containing only valid, standardized records.

df2 = df.dropna()
print(df2)