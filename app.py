import streamlit as st
import requests

# Page config
st.set_page_config(page_title='Weather App', layout='wide')


col1, col2, col3 = st.columns([3, 2.5, 3]) # Adjust column ratios as needed

with col2:
    st.title(":rainbow[Live Weather App]")

st.divider()    



def apply_dark_theme():
    st.markdown("""
        <style>
        .stApp {
            background-color: #1e1e1e;
            color: #ffffff;
        }
        h1, h2, h3, h4, h5, h6, p, label, .css-1v0mbdj, .css-1c7y2kd {
            color: #ffffff !important;
        }
        </style>
    """, unsafe_allow_html=True)

apply_dark_theme()

# ✅ Default background on app load
def set_default_background():
    bg_url = "https://media3.giphy.com/media/fe3zisUnJjbqM/giphy.gif"  # Default background
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("{bg_url}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

set_default_background()

# Sidebar settings
st.sidebar.header('⚙️ Settings')
unit = st.sidebar.selectbox("Temperature Unit: ", ['Celsius', 'Fahrenheit'])
days = st.sidebar.slider('Forecast Days', min_value=1, max_value=7, value=3)
show_wind = st.sidebar.checkbox('Show Wind Speed', value=True)
show_humidity = st.sidebar.checkbox('Show Humidity', value=True)

# Emoji mapper
def get_weather_emoji(condition):
    condition = condition.lower()
    if 'rain' in condition:
        return '🌧️'
    elif 'cloud' in condition:
        return '☁️'
    elif 'sun' in condition or 'clear' in condition:
        return '☀️'
    elif 'mist' in condition or 'fog' in condition:
        return '🌫️'
    elif 'snow' in condition:
        return '❄️'
    elif 'thunder' in condition:
        return '⛈️'
    else:
        return '🌈'

# Weather-based background
def set_weather_background(condition):
    condition = condition.lower()
    if 'rain' in condition:
        bg_url = "https://media4.giphy.com/media/26DMWExfbZSiV0Btm/giphy.gif"
    elif 'cloud' in condition:
        bg_url = "https://media3.giphy.com/media/G1T5M0qT6ZJlu/giphy.gif"
    elif 'sun' in condition or 'clear' in condition:
        bg_url = "https://media0.giphy.com/media/67uxmHhIF3uh6Ph8ew/giphy.gif"
    elif 'mist' in condition:
        bg_url = "https://media2.giphy.com/media/RI42LtoMA5mxi/giphy.gif"
    elif 'snow' in condition:
        bg_url = "https://media4.giphy.com/media/FoVi0LDjy1XS8/giphy.gif"
    else:
        bg_url = "https://media3.giphy.com/media/fe3zisUnJjbqM/giphy.gif"

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("{bg_url}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Input
city = st.text_input('Enter City Name: ')
api_key = 'e2d4496e532f41c0a7a172522252709'
base_url = 'http://api.weatherapi.com/v1'

# Fetch weather
if st.button('Get Weather') and city:
    url = f'{base_url}/forecast.json?key={api_key}&q={city}&days={days}&aqi=no'

    with st.spinner('Fetching weather data...'):
        r = requests.get(url)

        if r.status_code == 200:
            data = r.json()

            loc = data['location']['name']
            country = data['location']['country']
            temp_c = data['current']['temp_c']
            temp_f = data['current']['temp_f']
            cond = data['current']['condition']['text']
            icon = 'https:' + data['current']['condition']['icon']
            humidity = data['current']['humidity']
            wind = data['current']['wind_kph']

            # ✅ Change background based on weather
            set_weather_background(cond)

            
            st.subheader(f'{loc}, {country}')
            st.image(icon, width=80)

            col1, col2 = st.columns(2)
            with col1:
                temp_display = temp_c if unit == 'Celsius' else temp_f
                st.write(f'🌡️ Temperature: {temp_display} {unit[0]}')
            with col2:
                st.write(f'{get_weather_emoji(cond)} Condition: {cond}')

            if show_humidity:
                st.write(f'💧 Humidity: {humidity}%')
            if show_wind:
                st.write(f'💨 Wind Speed: {wind} kph')

            st.divider()
            st.header(f'📅 {days}-Day Forecast')

            forecast_day = data['forecast']['forecastday']
            for day in forecast_day:
                date = day['date']
                condition = day['day']['condition']['text']
                icon_url = 'https:' + day['day']['condition']['icon']

                min_temp = day['day']['mintemp_c'] if unit == 'Celsius' else day['day']['mintemp_f']
                max_temp = day['day']['maxtemp_c'] if unit == 'Celsius' else day['day']['maxtemp_f']

                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.write(f'📅 {date}')
                with col2:
                    st.image(icon_url, width=50)
                with col3:
                    st.write(f'⬇ Min: {min_temp} {unit[0]}')
                with col4:
                    st.write(f'⬆ Max: {max_temp} {unit[0]}')

                st.write(f'{get_weather_emoji(condition)} {condition}')
                st.divider()

        else:
            st.error('City not found or API error. Please check the city name and try again.')
