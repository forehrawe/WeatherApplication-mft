from flask import Flask, render_template, request
from datetime import datetime
from models import Weather
import requests

app = Flask(__name__)

@app.route('/', methods=['GET','POST'])
def index():
    status = None
    result = None
    
    if request.method == 'POST':
        
        city = request.form.get('city')
        api = 'fe0cce577b12fb0ea027917dbffb7c8b'
        url = 'https://api.openweathermap.org/data/2.5/weather'
        params = { 'q':city, 'appid':api, 'units':'metric' }

        try:
            result = requests.get(url=url, params=params).json()
            temp = result['main']['temp']
            date = datetime.now()
            humidity = result['main']['humidity']
            pressure = result['main']['pressure']
            icon = result['weather'][0]['icon']
            description = result['weather'][0]['description']
            Weather.create(city=city, temp=temp, date=date, pressure=pressure, humidity=humidity, icon=icon, description=description)
            status = 'Successfully Saved'
        except:
            status = 'Error'
    
    return render_template('index.html', result=result, status=status)


if __name__ == '__main__':
    app.run(debug=True)