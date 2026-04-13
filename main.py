#from services1.openweather_api import get_weather
#from services1.excel_files import save_to_excel, read_excel
from services1.dashboard import render_dashboard
import time

# while True:
#     weather = get_weather("Warszawa")
#     save_to_excel([weather])
#     print("Pobieram i zapisuję dane")
#     time.sleep(5)


# result = read_excel("weather_data.xlsx")

render_dashboard("lisbon1.xlsx")