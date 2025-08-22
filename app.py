from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# In-memory storage of bookings
bookings = []

@app.route("/booking", methods=["GET"])
def booking_form():
    return render_template("booking.html")

@app.route("/booking", methods=["POST"])
def booking_submit():
    name = request.form.get("name")
    destination = request.form.get("destination")
    travel_date = request.form.get("travel_date")

    if not name or not destination or not travel_date:
        return "All fields are required", 400

    # Save booking
    bookings.append({
        "name": name,
        "destination": destination,
        "travel_date": travel_date
    })

    # Redirect to dynamic confirmation page
    return redirect(url_for("booking_confirm", name=name))

@app.route("/booking/confirm/<name>")
def booking_confirm(name):
    # Get booking details for this name
    booking = next((b for b in bookings if b["name"] == name), None)
    if not booking:
        return f"No booking found for {name}", 404
    return render_template("confirm.html", booking=booking)

@app.route("/deals")
def deals():
    destination = request.args.get("destination")
    if destination:
        filtered = [b for b in bookings if b["destination"].lower() == destination.lower()]
    else:
        filtered = bookings
    return jsonify(filtered)

if __name__ == "__main__":
    app.run(debug=False)
