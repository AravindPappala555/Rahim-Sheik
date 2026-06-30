# Multi-Task CNN Cardiac Diagnostics Prototype

A fully functional Flask web prototype for automated detection of cardiac abnormalities from Echocardiograms. This implementation adheres to the architectural requirements outlined in the project documentation while using simulated standard-library logic for processing delays and outputs.

## Requirements
- Python 3.10+ or Docker Desktop

## Running Locally (Standard)
1. Install dependencies:
   `pip install -r requirements.txt`
2. Run the application:
   `python app.py`
3. Access the web interface at `http://localhost:5000`

## Running via Docker
1. Ensure Docker is running.
2. In the project root, run:
   `docker-compose up --build -d`
3. Access the web interface at `http://localhost:5000`
4. To stop the container:
   `docker-compose down`

## System Behavior
- Accepts `.avi`, `.mp4`, or `.csv` files up to 100MB.
- Background asynchronous processing simulates the U-Net/ResNet model inference.
- Delays are dynamically scaled based on file types (45-60s for video formats).
- Live polling updates the UI terminal log for the user before revealing the calculated LVEF, Abnormality flag, and View Class.