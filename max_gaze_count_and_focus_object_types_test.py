import pandas as pd
import numpy as np




# Load the Excel file
file_path = 'C:/Users/11/AppData/Local/CarlaUE4/Saved/cmy_20240104_AV_1_cut.xlsx'  # Replace with the path of your file
df = pd.read_excel(file_path)

# print(df['ActorName'])

actor_name_frequency = df['ActorName'][354:454].value_counts()
unique_actor_names_count = df['ActorName'][354:454].nunique()


print(actor_name_frequency)

print('------------')


print(df['ActorName'][354:454].value_counts()[0])
print(actor_name_frequency[0])
print(unique_actor_names_count)

