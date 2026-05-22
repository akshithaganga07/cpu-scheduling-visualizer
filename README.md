# CPU Scheduling Visualizer

A web-based tool to simulate and visualize CPU scheduling algorithms.
Built with Python (Flask) + HTML/CSS/JavaScript.

## Algorithms Included
- FCFS — First Come First Serve
- SJF  — Shortest Job First (Non-preemptive)
- RR   — Round Robin (configurable quantum)
- Priority Scheduling (Non-preemptive)

## How to Run on Your Laptop

### Step 1 — Make sure Python is installed
Open your terminal (Command Prompt or PowerShell on Windows) and type:
```
python --version
```
You should see Python 3.x. If not, download from https://python.org

### Step 2 — Install Flask
```
pip install flask
```

### Step 3 — Navigate to the project folder
```
cd cpu_scheduler
```

### Step 4 — Run the app
```
python app.py
```

### Step 5 — Open in browser
Go to: http://127.0.0.1:5000

## Project Structure
```
cpu_scheduler/
│
├── app.py              ← Flask backend (all scheduling logic)
├── requirements.txt    ← Python dependencies
└── templates/
    └── index.html      ← Frontend (HTML + CSS + JS + Chart.js)
```

## Features
- Add/remove processes dynamically
- Switch between 4 algorithms instantly
- Animated color-coded Gantt chart
- Metrics: Avg waiting time, turnaround time, CPU utilization, throughput
- Stacked bar chart comparing waiting vs burst time per process

## Technologies Used
- Python 3, Flask (backend + routing)
- HTML5, CSS3, JavaScript ES6 (frontend)
- Chart.js (bar chart visualization)
- REST API (frontend calls /simulate endpoint)
