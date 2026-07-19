# SkyCast - Real-Time Weather Application

A modern, responsive, and interactive Weather Application built using Python, Django, HTML5, CSS3 (with Glassmorphism design), Bootstrap 5, and JavaScript. The application fetches current weather statistics worldwide in real-time from the OpenWeatherMap Current Weather API.

## Features
- **Visual Design**: Sleek purple-blue gradient background, custom typography using Google Fonts (Outfit), hover scale animations, and soft shadows.
- **Glassmorphism UI**: Semi-transparent card overlays utilizing CSS `backdrop-filter`.
- **Global Search**: Search for weather details in any city globally. Supports pressing "Enter" or clicking the Search button.
- **Real-Time Data Display**:
  - City Name and Country
  - Current Localized Date & Time (adjusted for target city's timezone offset)
  - Current Temperature and "Feels Like" Temperature (Celsius)
  - Weather Condition description and floating, animated official OpenWeatherMap icon
  - Detailed parameters: Humidity (%), Wind Speed (km/h), Barometric Pressure (hPa), Visibility (km), Sunrise, and Sunset times.
- **Client-Side and Server-Side Validation**: Ensures input field is not empty, styles error state on empty inputs, and blocks form submits.
- **Loading Overlay**: A full-screen glassmorphism loader appears during active API fetches.
- **Interactive Alerts**: Displays clean, dismissible alerts for invalid inputs, missing cities, incorrect API configurations, or offline states.
- **Responsive Layout**: Designed for desktops, tablets, and mobile screens.

---

## Folder Structure

```
weather_app/
│
├── weather_project/      # Django Configuration Project
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── weather/              # Django Main App
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       └── script.js
│   ├── templates/
│   │   └── weather/
│   │       └── index.html
│   ├── __init__.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── manage.py             # Django CLI runner
├── requirements.txt      # Dependency manifest
├── .env                  # Environment Variables configuration (API Key)
└── README.md             # Documentation
```

---

## Installation & Setup

Follow these steps to run the application locally.

### Prerequisites
- Python 3.12+ installed on your system.
- An API Key from [OpenWeatherMap](https://openweathermap.org/api) (current weather API).

### 1. Clone the repository
Extract or navigate into the workspace folder containing `weather_app/`:
```bash
cd weather_app
```

### 2. Set up the Virtual Environment
Create a Python virtual environment:
```bash
# On Windows
python -m venv venv

# On macOS/Linux
python3 -m venv venv
```

Activate the virtual environment:
```bash
# On Windows (Command Prompt)
venv\Scripts\activate.bat

# On Windows (PowerShell)
.\venv\Scripts\Activate.ps1

# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
Install packages listed in `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 4. Configure API Key
Create a `.env` file in the root directory (alongside `manage.py`) if not already present. Put your OpenWeatherMap API key into it:
```env
DEBUG=True
SECRET_KEY=django-insecure-your-secret-key-here
OPENWEATHER_API_KEY=your_actual_openweathermap_api_key_here
```
> **Note**: Replacing `your_actual_openweathermap_api_key_here` with a valid key is necessary to fetch live data.

### 5. Run Database Migrations
Initialize the Django SQLite database:
```bash
python manage.py migrate
```

### 6. Start the Development Server
Run the local dev server:
```bash
python manage.py runserver
```
Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your web browser to access SkyCast.

---

## Screenshots Placeholder
Here's where user screenshots can be included:

*Landing Page:*
`![Landing Page Mockup](https://images.unsplash.com/photo-1592210454359-9043f067919b?w=600&auto=format&fit=crop&q=60)`

*Weather Report Card:*
`![Weather Report Card Mockup](https://images.unsplash.com/photo-1504608524841-42fe6f032b4b?w=600&auto=format&fit=crop&q=60)`

---

## Technical Highlights & Best Practices
- **PEP 8 Compliance**: Clean variable names, imports grouped correctly, and standard spacing.
- **Environment Separation**: API keys and production toggles are decoupled using `python-decouple`.
- **Timezone Aware Offset Arithmetic**: Real-time datetime conversions show actual local time at the query location instead of the user's browser location.
- **Performance**: Lightweight vanilla CSS/JS minimizes page load overhead and keeps styling customized without heavy framework lock-ins.
