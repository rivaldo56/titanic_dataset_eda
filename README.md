# 🚢 Titanic Dataset - Interactive EDA Dashboard

An interactive exploratory data analysis (EDA) dashboard for the Titanic dataset built with Dash and Plotly.

## Features

- **Interactive Filters**: Filter data by passenger class, gender, and age range
- **7 Interactive Visualizations**:
  - Survival Rate Distribution (Pie Chart)
  - Age Distribution by Survival Status (Histogram)
  - Fare Distribution by Survival Status (Box Plot)
  - Passenger Count by Embarkation Port (Bar Chart)
  - Survival Rate by Passenger Class (Bar Chart)
  - Survival by Family Size (Bar Chart)
  - Feature Correlation Heatmap
- **Real-time Updates**: All charts update instantly based on filter selections
- **Modern UI**: Clean and professional interface with responsive design

## Installation

1. Clone or navigate to the project directory:
```bash
cd /home/rivaldo/codes/titanic_eda
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the application:
```bash
python app.py
```

The dashboard will be available at: `http://localhost:8050`

## Dataset

The application automatically loads the Titanic dataset from an online source. No manual download required.

## Technologies Used

- **Dash**: Web framework for building interactive dashboards
- **Plotly**: Interactive visualization library
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing

## Key Insights Available

- Survival rates across different passenger demographics
- Impact of passenger class on survival
- Age and fare distributions
- Family size effects on survival
- Correlation between different features

Enjoy exploring the Titanic dataset! 🚢
