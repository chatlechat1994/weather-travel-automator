# 🌦️ Weather Travel Automator

A Python-based automation tool that fetches live weather data for multiple cities, provides smart travel advice based on temperature, and logs the results to a local file.

## 🚀 Features
- **Live API Integration**: Uses the `wttr.in` API for real-time weather data.
- **Decision Engine**: Automatically categorizes weather as SUNNY, CHILLY, or COLD.
- **Batch Processing**: Handles multiple cities in one execution.
- **Automated Logging**: Saves every run to `weather_log.txt` for history tracking.
- **Unit Testing**: Includes a `pytest` suite to ensure logic reliability.

## 🛠️ Installation & Setup
1. **Clone the repository**:
   ```bash
   git clone https://github.com/chatlechat1994/Weather-Travel-Automator.git
   cd Weather-Travel-Automator
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 💻 How to Use
Run the main automation script:

```bash
python get_weather.py
```

Check the results in the terminal or open `weather_log.txt` to see the saved history.

## 🧪 Testing
To run the automated test suite and verify the logic:

```bash
python -m pytest test_weather.py
```

## 📂 Project Structure
- `get_weather.py`: Main logic and API handling.
- `test_weather.py`: Automated test cases.
- `weather_log.txt`: Generated history of weather checks.
- `.gitignore`: Keeps the repository clean by ignoring cache and logs.