from django.shortcuts import render
import requests
import datetime

def home(request):
    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'Indore'
    
    # Fix the URL - add f-string formatting
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=28e62145a0670ea02748a341a8bdc28d'
    PARAMS = {'units': 'metric'}

    data = requests.get(url, PARAMS).json()

    description = data['weather'][0]['description'] 
    icon = data['weather'][0]['icon']   
    temp = data['main']['temp']

    day = datetime.date.today()

    # Fix the return statement syntax
    return render(request, 'weatherapp/index.html', {
        'description': description,
        'icon': icon,
        'temp': temp,
        'day': day,
        'city': city,  # Added city to context
    })
 