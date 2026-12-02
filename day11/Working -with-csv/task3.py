import pandas as pd

df=pd.read_csv("C:\\Users\\DELL\\Documents\\Python-Internship-BB7-2026\\day11\\Working -with-csv\\marks.csv")

Average=df['Maths'].mean()
topper_index =df['Maths'].idxmax()
topper_record = df.loc[topper_index]

print(f"Average marks is : {Average}")

print("\n--- Topper Details ---")
print(f"Name: {topper_record['Student']}")