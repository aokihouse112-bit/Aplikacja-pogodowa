from services.openweather_api import get_weather
import time
from services.excel_files import save_to_excel
from services.dashboard import render_dashboard

# while True:
#     weather = get_weather("Warszawa")
#     save_to_excel([weather])
#     print(weather)
#
#     time.sleep(5)

# result = read_excel("weather_data.xlsx")
render_dashboard("lisbon1.xlsx")