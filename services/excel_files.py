import pandas as pd
import openpyxl
import os


def save_to_excel(data):
    try:
        new_df= pd.DataFrame(data)
        if os.path.exists("weather_data.xlsx"):
            current = pd.read_excel("weather_data.xlsx")
            concat_data = pd.concat([current,new_df],ignore_index=True)
            concat_data.to_excel("weather_data.xlsx")
        else:
            new_df.to_excel("weather_data.xlsx")
        # df.to_excel("weather_data.xlsx")

    except Exception as e:
        print(e)