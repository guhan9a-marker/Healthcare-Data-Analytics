import pandas as pd

df=pd.read_csv(r"C:\Users\GUHAN\OneDrive\Documents\Datasets\Health Care.csv")
print(df)

df["Name"]=df["Name"].str.upper()
print(df)


df["Name"]=df["Name"].str.title()
print(df)

df=df.drop_duplicates()
print(df)

print(df.isnull().sum())

negative_count = (df["Billing Amount"] < 0).sum()

print("Total negative values:", negative_count)

negative_values = df[df["Billing Amount"] < 0]

print(negative_values)

df = df[df["Billing Amount"] >= 0]
print(df)

df.to_excel(r"C:\Users\GUHAN\OneDrive\Documents\Datasets\Healthcare.xlsx", index=False)


#new_df = pd.read_excel(r"C:\Users\GUHAN\OneDrive\Documents\Datasets\Healthcare.xlsx")
#print(new_df)