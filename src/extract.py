import requests

url = "https://api.open-meteo.com/v1/forecast"
#param = {'latitude': '22.601053', 'longitude': '88.31776'}

def fetch_weather(lat,long,daily_variables, timezone = 'auto', past_days = 3):
    param = {'latitude': lat , 'longitude': long,
                         'daily':",".join(daily_variables)}
    response = requests.get(url, params=param, timeout=10)
    response.raise_for_status()
    return response.json()


if __name__== "__main__":
    print(fetch_weather(22.601053, 88.31776,['temperature_2m_max','temperature_2m_min','precipitation_sum']))
