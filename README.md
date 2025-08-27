# meet-room-booking-application

# Booking API

This project is a FastAPI application designed for managing bookings and checking availability. It utilizes SQLite for database management and Redis for caching and idempotency.

## Project Structure

```
booking_api
├── app
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── db.py
│   ├── redis.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── utils.py
│   ├── routes
│   │   ├── __init__.py
│   │   ├── bookings.py
│   │   └── availability.py
│   └── middleware
│       └── idempotency.py
├── tests
│   ├── test_bookings.py
│   └── test_availability.py
├── requirements.txt
└── README.md
```

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd booking_api
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   uvicorn app.main:app --reload
   ```

4. **Access the API:**
   Open your browser and navigate to `http://127.0.0.1:8000/docs` to view the interactive API documentation.

## Usage

- **Bookings:**
  - Create, retrieve, update, and delete bookings using the `/v1/bookings` endpoints.

- **Availability:**
  - Check availability using the `/v1/availability` endpoint.
