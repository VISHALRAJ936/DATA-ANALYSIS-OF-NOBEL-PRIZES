import pandas as pd
df=pd.read_csv(r"C:\Users\VISHAL RAJ\OneDrive\Desktop\MBA RESEARCH\IIM INTERNSHIP\NOBELPRIZE_PROJECT\Nobel+Prize+Analysis+Start\nobel_prize_data.csv")
print(df)
print(df.shape) #gives (rows,columns)
#What are the column names and what kind of data is inside of them?
print(df.info()) # It gives name of all columns with their data types.
year=df.year
print(min(year)) #In which year was the Nobel prize first awarded?
print(max(year)) #Which year is the latest year included in the dataset?
df1=df.drop_duplicates() #Are there any duplicate values in the dataset?
print(df1.shape) 
print(f'Any Duplicates? {df.duplicated().values.any()}')
print(f'Are there any NaN values in the data ? {df.isna().values.any()}')
print(df.isna().sum()) #gives number of NaN values in each column.
col_subset= ['year', 'category','laureate_type','birth_date', 'full_name', 'organization_name']
subset_df=df.loc[df.birth_date.isna()][col_subset]
print(subset_df)
df.birth_date=pd.to_datetime(df.birth_date)#changing the datatype of the birth_date.
print(df.info())
pd.set_option('display.max_columns', None)
print(df)
seperated_values=df.prize_share.str.split('/',expand=True)
numerator=pd.to_numeric(seperated_values[0])
denominator=pd.to_numeric(seperated_values[1])
df['share_pct']=numerator/denominator
print(df.info())
print(df)
female_df=df.loc[df.sex=="Female"][["year","full_name","category","birth_country_current","laureate_type"]]
print(female_df)
#Reqiured info. of first 5 female nobel laureates.
print(female_df.head(5))
#..........................................................#
#Some People who got a Nobel Prize more than once.         #
is_winner=df.duplicated(subset=['full_name'],keep=False)   #
multiple_winners=df[is_winner]                             #
print(multiple_winners)                                    #
#..........................................................#
#First Prize in the field of Physics.
print("First Prize in the field of Physics.")
FIRST_PHYSICS_LAUREATE=df.loc[df.category=="Physics"][["year","full_name"]].head(1)
print(FIRST_PHYSICS_LAUREATE)
#First Prize in the field of Economics.
print("First Prize in the field of Economics.")
FIRST_ECONOMICS_LAUREATE=df.loc[df.category=="Economics"][["year","full_name"]].head(1)
print(FIRST_ECONOMICS_LAUREATE)
#Calculation Of Number Of Prizes In Each Category
Cat_men_women=df.groupby(['category','sex'],as_index=False).agg({'prize':pd.Series.count})
Cat_men_women.sort_values('prize',ascending=False,inplace=True)
print(Cat_men_women)
#Creating a data frame for roling avg graph
plot_df=df.groupby(['year']).agg({'prize':pd.Series.count})
plot_df['Rolling Average']=plot_df['prize'].rolling(window=5,center=True).mean()
print(plot_df)
#print(plot_df.info())
#print(df.dtypes)










































































































