from fastapi import FastAPI

app = FastAPI()

flights = [
    {
        "id": 1,
        "from_city": "Bangalore",
        "to_city": "Delhi",
        "airline": "IndiGo",
        "price": 5000
    },
    {
        "id": 2,
        "from_city": "Mumbai",
        "to_city": "Chennai",
        "airline": "Air India",
        "price": 4500
    }
]

bookings = []

@app.get("/")
def home():
    return {"message": "Airline Booking API Running"}

@app.get("/flights")
def get_flights():
    return flights

@app.post("/book")
def book_flight(data: dict):
    bookings.append(data)
    return {"status": "success", "booking": data}

@app.get("/bookings")
def get_bookings():
    return bookings