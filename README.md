# Vehicle Insurance Fraud Detection System

A real-time system for detecting insurance fraud using vehicle registration numbers.

## Overview

This system analyzes vehicle registration data and insurance claims to identify potential fraud in real-time. It uses machine learning models and rule-based systems to detect anomalies and suspicious patterns.

## Features

- Real-time fraud detection using vehicle registration numbers
- Historical data analysis for pattern recognition
- API endpoints for integration with existing systems
- Dashboard for monitoring and alerts
- Scalable architecture for high-volume processing

## Setup

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Configure environment variables in `.env` file
4. Run database migrations: `flask db upgrade`
5. Start the API server: `python -m api.main`

## Architecture

The system consists of several components:
- Data ingestion pipeline for vehicle registration data
- Preprocessing and feature engineering
- Machine learning models for fraud detection
- Real-time scoring API
- Monitoring and alerting system

## API Usage

```python
import requests

# Example API call to check a vehicle
response = requests.post(
    "http://localhost:5000/api/v1/check-vehicle",
    json={"registration_number": "AB12XYZ"}
)
print(response.json())
```

## License

MIT