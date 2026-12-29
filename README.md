# Habit Tracker

A simple web app to track daily habits and see your progress, built with Python, SQLite and Streamlit.

## Features

- Add and delete habits
- Check off habits each day
- Current streak for each habit
- Completion percentage since the habit was added
- Chart of habits completed in the last 7 days

## Tech Stack

- **Python**: application logic
- **SQLite**: local data storage
- **Streamlit**: web interface
- **pandas**: chart data

## Getting Started

```bash
git clone https://github.com/poorvi-sachin/habit-tracker.git
cd habit-tracker
pip install -r requirements.txt
streamlit run habit_tracker.py
```

The app opens at `http://localhost:8501`.

## Usage

1. Type a habit name and click **Add habit**.
2. Tick the checkbox when you complete it.
3. Check your streak, completion percentage and weekly chart.

## Project Structure

```
habit-tracker/
├── habit_tracker.py    # App code
├── requirements.txt    # Dependencies
├── .gitignore
└── README.md
```

A `habits.db` file is created automatically on first run.
