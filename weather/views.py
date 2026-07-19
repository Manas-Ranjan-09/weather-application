import datetime
from django.shortcuts import render
from django.conf import settings
import requests

def index(request):
    weather_data = None
    error_msg = None
    city = request.GET.get('city', '').strip()

    if city:
        api_key = getattr(settings, 'OPENWEATHER_API_KEY', None)
        if not api_key or api_key == 'your_openweathermap_api_key_here':
            error_msg = "OpenWeatherMap API Key is not configured. Please add your actual API key to the .env file."
        else:
            api_url = 'https://api.openweathermap.org/data/2.5/weather'
            params = {
                'q': city,
                'appid': api_key,
                'units': 'metric'  # Fetch values in Celsius
            }
            try:
                response = requests.get(api_url, params=params, timeout=10)
                data = response.json()

                if response.status_code == 200:
                    timezone_offset = data.get('timezone', 0)
                    
                    # Compute the local time of the queried city
                    utc_now = datetime.datetime.now(datetime.timezone.utc)
                    city_local_time = utc_now + datetime.timedelta(seconds=timezone_offset)
                    
                    sunrise_timestamp = data['sys'].get('sunrise')
                    sunset_timestamp = data['sys'].get('sunset')
                    
                    if sunrise_timestamp:
                        sunrise_utc = datetime.datetime.fromtimestamp(sunrise_timestamp, datetime.timezone.utc)
                        sunrise_local = sunrise_utc + datetime.timedelta(seconds=timezone_offset)
                        sunrise_str = sunrise_local.strftime('%I:%M %p')
                    else:
                        sunrise_str = 'N/A'
                        
                    if sunset_timestamp:
                        sunset_utc = datetime.datetime.fromtimestamp(sunset_timestamp, datetime.timezone.utc)
                        sunset_local = sunset_utc + datetime.timedelta(seconds=timezone_offset)
                        sunset_str = sunset_local.strftime('%I:%M %p')
                    else:
                        sunset_str = 'N/A'

                    # Format visibility into kilometers
                    visibility_meters = data.get('visibility', 0)
                    visibility_km = round(visibility_meters / 1000, 1)

                    weather_data = {
                        'city_name': data.get('name'),
                        'country': data['sys'].get('country'),
                        'temp': round(data['main'].get('temp')),
                        'feels_like': round(data['main'].get('feels_like')),
                        'condition': data['weather'][0].get('main'),
                        'description': data['weather'][0].get('description'),
                        'icon': data['weather'][0].get('icon'),
                        'humidity': data['main'].get('humidity'),
                        'pressure': data['main'].get('pressure'),
                        'wind_speed': round(data['wind'].get('speed') * 3.6, 1), # Convert m/s to km/h
                        'visibility': visibility_km,
                        'sunrise': sunrise_str,
                        'sunset': sunset_str,
                        'date_time': city_local_time.strftime('%A, %b %d, %Y - %I:%M %p')
                    }
                elif response.status_code == 404:
                    error_msg = f"City '{city}' not found. Please check spelling and try again."
                elif response.status_code == 401:
                    error_msg = "Invalid API Key. Please verify your OpenWeatherMap key configuration."
                else:
                    error_msg = f"Weather service error (code {response.status_code}). Please try again."
            except requests.ConnectionError:
                error_msg = "Internet connection is unavailable. Please verify your network connection."
            except requests.Timeout:
                error_msg = "Weather service request timed out. Please try again."
            except Exception as e:
                error_msg = f"An unexpected error occurred: {str(e)}"

    context = {
        'weather_data': weather_data,
        'error_msg': error_msg,
        'search_query': city
    }
    return render(request, 'weather/index.html', context)
