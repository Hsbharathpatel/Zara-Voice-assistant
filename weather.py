import requests

# Replace with your actual OpenWeatherMap API key
api_key = '50812897d0c7cfd89b05d1d10a96ed59'
# Replace with the name of the city you want to fetch the weather for
city = 'mangaluru'

# Construct the API request URL
api_address = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}'

# Fetch the weather data
json_data = requests.get(api_address).json()

def temp():
    # Extract the temperature (in Kelvin) and convert it to Celsius
    temperature = round(json_data["main"]["temp"] - 273.15, 1)
    return temperature

def des():
    # Extract the weather description
    description = json_data["weather"][0]["description"]
    return description

# Output the temperature and weather description
