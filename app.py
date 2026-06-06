from flask import Flask, render_template, request

app = Flask(__name__)

rooms = [
    {
        "id": 1,
        "name": "Standard Room",
        "price": 80,
        "description": "Comfortable room with a queen bed, free Wi-Fi, and city view.",
    },
    {
        "id": 2,
        "name": "Deluxe Room",
        "price": 120,
        "description": "Spacious room with a king bed, work desk, and premium amenities.",
    },
    {
        "id": 3,
        "name": "Suite",
        "price": 180,
        "description": "Luxury suite with separate living area, minibar, and balcony.",
    },
]

bookings = []

@app.route('/', methods=['GET', 'POST'])
def index():
    message = None
    error = None
    booking = {
        "name": "",
        "email": "",
        "room_id": "1",
        "checkin": "",
        "checkout": "",
    }

    if request.method == 'POST':
        booking["name"] = request.form.get('name', '').strip()
        booking["email"] = request.form.get('email', '').strip()
        booking["room_id"] = request.form.get('room_id', '1')
        booking["checkin"] = request.form.get('checkin', '')
        booking["checkout"] = request.form.get('checkout', '')

        if not booking["name"]:
            error = "Please enter your name."
        elif not booking["email"]:
            error = "Please enter your email."
        elif not booking["checkin"] or not booking["checkout"]:
            error = "Please choose check-in and check-out dates."
        else:
            selected_room = next((room for room in rooms if str(room["id"]) == booking["room_id"]), None)
            if selected_room is None:
                error = "Please select a valid room."
            else:
                bookings.append({
                    "name": booking["name"],
                    "email": booking["email"],
                    "room": selected_room["name"],
                    "price": selected_room["price"],
                    "checkin": booking["checkin"],
                    "checkout": booking["checkout"],
                })
                message = f"Thank you, {booking['name']}! Your {selected_room['name']} is booked from {booking['checkin']} to {booking['checkout']}."
                booking = {"name": "", "email": "", "room_id": "1", "checkin": "", "checkout": ""}

    return render_template(
        'index.html',
        rooms=rooms,
        bookings=bookings,
        booking=booking,
        message=message,
        error=error,
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
