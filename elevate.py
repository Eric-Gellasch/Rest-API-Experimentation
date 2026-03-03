# flask is the server running our API
from flask import Flask, jsonify

app = Flask(__name__)

# elevator state (global variable for simplicity)
elevator = {
    "current_floor": 1,
    "door": "closed",
    "moving": False
}


@app.route("/elevator/status")
def get_status():
    return jsonify(elevator)


@app.route("/elevator/go-to/<int:floor>")
def move_elevator(floor):

    elevator["moving"] = True

    # move elevator
    elevator["current_floor"] = floor

    elevator["moving"] = False

    return jsonify({
        "message": f"Elevator moved to floor {floor}",
        "status": elevator
    })


@app.route("/elevator/open-door")
def open_door():
    elevator["door"] = "open"

    return jsonify({
        "message": "Door opened",
        "status": elevator
    })


@app.route("/elevator/close-door")
def close_door():
    elevator["door"] = "closed"

    return jsonify({
        "message": "Door closed",
        "status": elevator
    })


if __name__ == "__main__":
    app.run(debug=True)
