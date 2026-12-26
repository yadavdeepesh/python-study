import pandas as pd
import numpy as np

# data = pd.Series([10, 20, 30, 40])
# create a pandas series 
# print(data)


# data frame in pandas

# data ={
#     "Name":["deepesh","shubham","dharmesh"],
#     "Age":[32,34,43]
# }

# df = pd.DataFrame(data)

# print(df)

# marks = [75, 80, 90]

# series = pd.Series(
#     marks,
#     index=["Rahul", "Amit", "Deepesh"]
# )

# print(series)
# # print(type(series))
# print(series["Rahul"])
# print(series["Deepesh"])

# create a pandas series with custom index

# Values = [10, 20, 30, 40]

# series = pd.Series(
#     Values,
#     index=["A", "B", "C", "D"]
# )

# print(series)
# print(series["A"])

# values = [55, 65, 75, 85, 95]

# series = pd.Series(
#     values,
#     index=["Rahul","Amit","Deepesh","Mohit","Ravi"]
# )

# print(series)
# print(series["Deepesh"])
# print(series["Ravi"])      

# create a attribute in pandas series
# print(series.index)
# print(series.values)
# print(series.dtype)
# print(series.shape)

# Series Indexing and Slicing

# print(series.iloc[0])
# print(series.iloc[1:4])
# print(series.loc["Amit"])

# print(series.iloc[0]) # prints the value at index 0
# print(series.iloc[4:5]) 
# print(series.iloc[2:5])
# print(series.loc["Deepesh":"Mohit"]) # prints the value at index "Deepesh"

# print(series.iloc[0:3])

# marks = pd.Series([12, 25, 38, 45, 60])

# Series Mathematical Operations

# print(marks.sum())
# print(marks.mean())
# print(marks.max())
# print(marks.min())  

# marks = pd.Series([40, 60, 70, 80, 90])

# print(marks[marks > 70])

# print(marks[marks < 70])

# print(marks[marks == 70])

# marks = pd.Series([35, 50, 65, 75, 85, 95])

# print(marks[marks > 70])

# print(marks[marks < 65])

# print(marks[marks == 75])

# print(marks[(marks > 50) & (marks < 90)])


# print(marks[(marks < 50) | (marks > 90)])

# marks = pd.Series([85, 40, 95, 60, 75])
# print("++++++")
# print(marks.sort_values())
# print(marks.sort_values(ascending=False))

# sort_index()
# Ye index ke according sorting karta hai.

# marks = pd.Series(
#     [85, 40, 95, 60],
#     index=["D", "A", "C", "B"]
# )

# print(marks.sort_index())
# practice questions
# marks = pd.Series([45, 90, 30, 75, 60])

# print(marks.sort_values())

# print(marks.sort_values(ascending=False))

# marks = pd.Series(
#     [85, 40, 95, 60],
#     index=["D", "A", "C", "B"]
# )

# print(marks.sort_index())

# marks = pd.Series([80, 90, np.nan, 70, np.nan])

# print(marks)

# Topic: Handling Missing Values
# Real-world data mein kabhi-kabhi values missing hoti hain. Pandas mein missing values ko generally NaN se represent kiya jata hai.

# marks = pd.Series([80, 90, np.nan, 70, np.nan])

# print(marks)   
# 2. isna() – Missing values check karna

# print(marks.isna()) 

# 3. notna() – Available values check karna
# print(marks.notna()) 

# 4. dropna() – Missing values remove karna
# print(marks.dropna()) 

# 5. fillna() – Missing values replace karna
# print(marks.fillna(0))


# marks = pd.Series([50, np.nan, 70, np.nan, 90])
# print(marks)

# print("+++++++")

# print(marks.isna()) # check for missing values

# print(marks.notna()) # check for available values

# print(marks.dropna()) # remove missing values

# print(marks.fillna(0)) # replace missing values with 0

# marks = pd.Series([80, np.nan, 60, np.nan, 90])
# print(marks)    

# mean_value=marks.mean()

# print("Mean value:", mean_value)
# print(marks.fillna(mean_value)) # replace missing values with mean value
# print(marks)


# data = pd.Series([10, 20, 10, 30, 20, 10, 40])

# print(data.value_counts())

# 3. Practical example
# Maan lo students ke results hain:

# results = pd.Series([
#     "Pass", "Fail", "Pass",
#     "Pass", "Fail", "Pass"
# ])

# print(results.value_counts())

# cities = pd.Series([
#     "Delhi", "Mumbai", "Delhi",
#     "Pune", "Mumbai", "Delhi",
#     "Pune"
# ])

# print(cities.value_counts())

# print(cities.value_counts(ascending=True))


# departments = pd.Series([
#     "IT", "HR", "IT", "Sales",
#     "HR", "IT", "Sales", "IT"
# ])

# print(departments.value_counts(ascending=True))

# 1. unique() – Saari unique values return karta hai.
# print(departments.unique())

# 2. nunique() – Total unique values ka count return karta hai.
# print(departments.nunique())

# cities = pd.Series([
#     "Delhi", "Mumbai", "Delhi",
#     "Pune", "Mumbai", "Delhi"
# ])
# print(cities.unique())
# print(cities.nunique())

# Topic 3: astype()
# Iska use Series ka data type change karne ke liye hota hai.

# marks = pd.Series([50, 60, 70, 80])
# print(marks.dtype)
# Ab integer ko float mein convert karte hain:
# marks = marks.astype(float)
# print(marks.dtype)

# ages = pd.Series([22, 25, 28, 30, 35])
# print(ages.dtype)
# convert to float
# ages = ages.astype(float)
# print(ages.dtype)

# Practice 2 – String conversion

# ages = pd.Series([22, 25, 28, 30, 35])
# print(ages.dtype)
# # convert to string
# ages = ages.astype(str)
# print(ages.dtype)

# names = pd.Series(["deepesh", "rahul", "amit"])
# print(names.dtype)

# result = names.map({
#     "deepesh": "Deepesh Kumar",
#     "rahul": "Rahul Sharma",
#     "amit": "Amit Singh"
# })

# print(result)

# departments = pd.Series(["IT", "HR", "IT", "Sales", "HR","Finance"])

# result = departments.map({
#     "IT": "Information Technology",
#     "HR": "Human Resources",
#     "Sales": "Sales Department"
   
# })
# print(result)

# Chalo, ab apply() ki practice continue karte hain.
# apply() ka use Series ke har element par function apply karne ke liye hota hai.

# numbers = pd.Series([35, 50, 65, 80, 90])
# print(numbers)

# result = numbers.apply(lambda x: x * 2)
# print(result)

# marks = pd.Series([35, 50, 65, 80, 90])
# print(marks)
# result  = marks.apply(lambda x: x + 5)
# print(result)

# result = marks.apply(lambda x: x * 2)
# print(result)

# departments = pd.Series(["IT", "HR", "IT", "Sales"])

# result = departments.replace("IT", "Technology")

# print(result)

# status = pd.Series(["Active", "Inactive", "Active", "Pending"])

# result = status.replace("Pending","Completed")
# print(result)

# Pehle isin() ki ek chhoti practice complete karte hain, phir DataFrame start karenge.
# cities = pd.Series(["Delhi", "Mumbai", "Pune", "Delhi", "Jaipur"])

# print(cities.isin(["Delhi","Pune"]))

# between() ka use kisi particular range ke andar values check karne ke liye hota hai.

# marks = pd.Series([25, 40, 55, 65, 75, 90])

# result = marks.between(40, 75)
# print(result)

# ages = pd.Series([18, 22, 25, 30, 35, 40, 45])
# result = ages.between(25, 40)
# print(result)

# Next topic: drop_duplicates()
# Iska use duplicate values remove karne ke liye hota hai.

# cities = pd.Series(["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai"])

# print(cities.drop_duplicates())

# departments = pd.Series(["IT", "HR", "IT", "Sales", "HR", "Finance"])
# print(departments.drop_duplicates())
# print(departments)

# result = departments.drop_duplicates()
# print(result)
# print(result.reset_index(drop=True))

# cities = pd.Series(["Delhi", "Pune", "Delhi", "Mumbai", "Pune"])
# result =cities.drop_duplicates()

# print(result.reset_index(drop=True))

# Next topic: reindex()
# reindex() ka use Series ke index ko change ya reorder karne ke liye hota hai.

# marks = pd.Series(
#     [80, 90, 70],
#     index=["Rahul", "Amit", "Deepesh"]
# )
# print(marks)

# reindex

# result = marks.reindex(["Deepesh", "Amit", "Rahul"])
# print(result)

# marks = pd.Series(
#     [80, 90, 70],
#     index=["Rahul", "Amit", "Deepesh"]
# )
# print(marks)

# result = marks.reindex(["Amit","Deepesh","Rahul"])
# print(result)

# Series – String Operations (.str)
# Pandas mein .str ka use text/string values par operations perform karne ke liye hota hai.

# Common methods:
# Method	Use
# .str.upper()	Capital letters
# .str.lower()	Small letters
# .str.title()	First letter capital
# .str.strip()	Extra spaces remove
# .str.contains()	Text search
# .str.replace()	Text replace
# .str.len()	String length

# names = pd.Series(["deepesh", "rahul", "amit", "rohit"])

# print(names.str.upper())  # Capital letters
# print(names.str.lower())  # Small letters
# print(names.str.title())  # First letter capital
# print(names.str.strip())  # Extra spaces remove

# names = pd.Series(["Deepesh", "Rahul", "Amit", "Rohit"])

# print(names.str.contains("a"))
# print(names.str.contains("i"))

# names = pd.Series(["Deepesh", "Rahul", "Amit"])

# result = names.str.replace("a", "A")
# print(result)

# cities = pd.Series(["Delhi", "Mumbai", "Jaipur"])

# print(cities.str.replace("i", "I"))

# names = pd.Series(["Deepesh", "Rahul", "Amit"])

# print(names.str.len())

# cities = pd.Series(["Delhi", "Mumbai", "Jaipur", "Pune"])
# print(cities.str.len()) 

# DateTime Operations
# Pandas mein DateTime ka use dates aur time ke saath work karne ke liye hota hai.

# Iske liye pd.to_datetime() use karte hain.

# Example 1: String ko DateTime mein convert karna

# dates = pd.Series(["2026-12-20", "2026-12-21", "2026-12-22"])
# # print(dates.dtype)
# dates = pd.to_datetime(dates)

# print(dates)
# print(dates.dtype)

# print(dates.dt.year)
# print(dates.dt.month)
# print(dates.dt.day_name())

dates = pd.Series(["2026-01-15", "2026-05-20", "2026-12-25"])

dates = pd.to_datetime(dates)

print(dates.dt.year)
print(dates.dt.month)

print(dates.dt.day_name())


