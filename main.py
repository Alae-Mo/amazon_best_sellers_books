import pandas as pd

# Reading the csv file and deleting duplicates
df= pd.read_csv("bestsellers.csv")
df.drop_duplicates(subset=["Name", "Author"], inplace=True)

# Exploring the dataset:
'''
print("========Info========")
print(df.info())

print("\n========Description========")
print(df.describe())

print("\n========First 5========")
print(df.head())

print("\n========Shape========")
print(df.shape)

print("\n========columns========")
print(df.columns)

print("\n========Authors========")
print(df["Author"])

print("\n========1st book========")
print(df.iloc[0])

print("\n========Books with ranking >= 4========")
print(df[df["User Rating"]> 4]["Name"])

print("\n========Cheapest Fiction Book (less than 10$)========")
print(df[(df["Price"] <= 10) & (df["Genre"] == "Fiction")][["Name", "Price"]])

print("\n============5 best selling authors============")
print(df["Author"].value_counts().head())

print("\n============Books with 4.8+ user ratings============")
print(df[df["User Rating"] >= 4.8]["Name"])

print("\n=======Which one performed better: fiction or non-fiction=======")
if (df[df["Genre"] == "Fiction"].shape[0]) > (df[df["Genre"] == "Non Fiction"].shape[0]):
    print("Fiction")
else:
    print("Non Fiction")

# A more concise method
print("Fiction" if df[df["Genre"] == "Fiction"].shape[0] > df[df["Genre"] == "Non Fiction"].shape[0] else "Non Fiction")
'''


# Renaming Columns and setting price type as float
df.rename(columns={"Name": "Title", "Year": "Publication Year", "User Rating": "Rating"}, inplace=True)
df["Price"] = df["Price"].astype(float)
print("Renamed columns, and changed Price's type to float\n")


# Average rating by Genre
print("\n============Avg Rating by Genre============")
print(df.groupby("Genre")["Rating"].mean())


# Best rated fiction books
print("\n===========Best rated fiction books===========")
best_fiction = df[(df["Genre"] == "Fiction") & (df["Rating"] >= 4.8)]["Title"].head()
for title in best_fiction:
    print(title)

# Best rated non-fiction books
print("\n=========Best rated non-fiction books=========")
best_non_fiction = df[(df["Genre"] == "Non Fiction") & (df["Rating"] >= 4.8)]["Title"].head()
for title in best_non_fiction:
    print(title)


# Exporting the Results to csv files
best_fiction.to_csv("Best_Fiction.csv")
best_non_fiction.to_csv("Best_Non_Fiction.csv")



