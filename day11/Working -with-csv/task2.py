import pandas as pd

df = pd.read_csv("C:\\Users\\DELL\\Documents\\Python-Internship-BB7-2026\\day11\\Working -with-csv\\products.csv")

filtered_df=df[df['Price'] > 5000]
print(filtered_df)