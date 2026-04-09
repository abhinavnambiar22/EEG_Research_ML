import pandas as pd

df=pd.read_excel(r"D:\Projects\EEG Research\EEG_Data\Excel\Subject1101\B1\data_B1(Non_Target)_trial001.xlsx")

print(df.head())

print(df.columns)

df.head(20).to_excel('sample_output.xlsx', index=False)