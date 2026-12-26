# DropWise

### Every Drop, Calculated. Every Drop, Conserved.

DropWise is a Python-based rainwater harvesting calculator designed to help users plan efficient rooftop rainwater collection and storage.

## About the Project

DropWise allows users to select their rooftop area directly on an interactive satellite map by drawing a polygon around it. Using rainfall data from Open-Meteo, it estimates the amount of rainwater that can be harvested and calculates a recommended storage tank capacity along with its estimated cost.

The goal is to make rainwater harvesting more practical, affordable, and accessible through technology.

## Features

- **Location Search:** Find your rooftop using Geoapify geocoding.
- **Interactive Satellite Map:** Explore locations using satellite imagery.
- **Rooftop Area Selection:** Draw a polygon around your terrace to calculate its area.
- **Undo and Clear:** Modify your selected rooftop boundary.
- **Rainfall Analysis:** Retrieve historical rainfall data using Open-Meteo.
- **Monthly Rainfall Chart:** Visualize rainfall distribution throughout the year.
- **Tank Capacity Recommendation:** Calculate the recommended rainwater storage capacity.
- **Cost Estimation:** Estimate the cost of the recommended storage tank.

## Technologies Used

- Python 3.12
- Flet
- Flet Map
- Geoapify API
- Open-Meteo API
- Requests

## How It Works

1. Search for your location.
2. View your rooftop on the satellite map.
3. Draw a polygon around your terrace.
4. Generate your rainwater harvesting report.
5. View the rooftop area, elevation, and monthly rainfall.
6. Get a recommended tank capacity and estimated cost.

## Installation

Clone the repository:

\`\`\`bash
git clone https://github.com/he-codes-25/DropWise.git
cd DropWise
\`\`\`

Install the dependencies:

\`\`\`bash
pip install -r requirements.txt
\`\`\`

Create a `.env` file and add your Geoapify API key:

\`\`\`env
GEOAPIFY_KEY=your_api_key_here
\`\`\`

Run the application:

\`\`\`bash
python Dropwise.py
\`\`\`

## APIs

- [Geoapify](https://www.geoapify.com/) – Location search and geocoding.
- [Open-Meteo](https://open-meteo.com/) – Historical rainfall and weather data.

## Purpose

DropWise aims to encourage sustainable water management by helping individuals understand their rainwater harvesting potential and make informed decisions about storage capacity and expenses.

**DropWise – Make Every Drop Count.**
