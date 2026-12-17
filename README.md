# EzzyDestination
*Have a smarter journey!*

An interactive traffic and mobility simulator that optimizes travel routes based on simulated congestion and road closures.

Inspired by my university engineering design project on
Vehicular Ad-Hoc Networks (VANETs).

## Features
- Graph-based routing using Dijkstra's algorithm.
- Dynamic rerouting based on changing traffic conditions.
- City Commute and Game Day simulation environments.
- Customizable congestion levels and road closures.
- Interactive road network visualization.
- Route comparison, estimated travel time, distance and time savings.

## Screenshots
### City Commute
![City Commute](assets/screenshots/city-commute.png)
### Game Day
![Game Day](assets/screenshots/game-day.png)
Under simulated heavy traffic, adaptive routing reduced
the estimated travel time from 28.5 to 16 minutes (43.9%).

## Tech Stack
Python · NetworkX · Streamlit · Plotly · Pytest · HTML · CSS

## Simulation Results
Under simulated game-day congestion:

| Metric | Result |
|---|---:|
| Normal travel time | 10 min |
| Original route under congestion | 28.5 min |
| Recommended route | 16 min |
| Time saved | 12.5 min |
| Travel time reduction | 43.9% |

## Installation
Requires Python 3.13 (tested version).
```bash
git clone https://github.com/Simran-Shekhar/EzzyDestination.git
cd EzzyDestination
python -m venv .venv
```
Activate the virtual environment (Windows):
```powershell
.\.venv\Scripts\Activate.ps1
```
Install dependencies and launch:
```bash
pip install -r requirements.txt
python -m streamlit run app.py
```
## Testing
```bash
python -m pytest -v
```
38 automated tests passed, covering routing, congestion, road closures, input validation and simulation behavior.

## Scope
The application uses simulated road networks and traffic conditions rather than live navigation data or actual VANET communication.

## Author
[Simran Shekhar](https://github.com/Simran-Shekhar)
