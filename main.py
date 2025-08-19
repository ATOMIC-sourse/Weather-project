
from deep_translator import GoogleTranslator
import requests
import geocoder

APIkey = '217ffcacbc9244174046c51fa7739a09'
location = geocoder.ip('me')
lat = location.lat
lon = location.lng
url = f'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={APIkey}&units=metric'


response = requests.get(url)
data = response.json()


city = GoogleTranslator(target='ru').translate(text=data['name'])
temp = data['main']['temp']
humidity = data['main']['humidity']
pressure = data['main']['pressure']
wind_speed = data['wind']['speed']
clouds = data['clouds']['all']
weather = GoogleTranslator(target='ru').translate(text=data['weather'][0]['description'])
text = (f'Температура в {city[:-1]}e {temp}°C, ощущается, как {data['main']['feels_like']}°C\n'
      f'{weather.capitalize()}\n'
      f'Давление воздуха - {pressure} гПа\n'
      f'Влажность воздуха - {humidity}%\n'
      f'Скорость ветра - {wind_speed} м/с\n'
      f'Облачность - {clouds}%')
print(text)