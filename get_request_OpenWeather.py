import requests

API_KAY = "943ab513ddfe143a3cef50e0d85e9e33"

city = input("Введите название города (на английском языке): ")

url = 'https://api.openweathermap.org/data/2.5/weather'

paramerts = {
    'q':city,
    'appid':API_KAY,
    'units':'metric',
    'lang':'ru'
}

responce = requests.get('url, paramers=paramerts')

temperature = responce['main'['temp']]
description = responce['weather'][0]['description']

print(f'Погода в городе {city}:')
print(f'Температура: {temperature}')
print(f'Описание: {description}')