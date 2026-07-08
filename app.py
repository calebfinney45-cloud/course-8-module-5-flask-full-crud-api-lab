from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulated data
class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}

# In-memory "database"
events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]

# TODO: Task 1 - Define the Problem
# Create a new event from JSON input
@app.route("/events", methods=["POST"])
def create_event():
    # TODO: Task 2 - Design and Develop the Code
    data = request.get_json()
    # Make sure 'title' is in incoming data
    if not data or 'title' not in data:
        return jsonify({"error": "Title is required"}), 400
    
    title = data.get('title')

    # TODO: Task 3 - Implement the Loop and Process Each Element
    if events:
        new_id = events[-1].id + 1
    else:
        new_id = 1

    new_event = Event(id=new_id, title=title)
    events.append(new_event)

    # TODO: Task 4 - Return and Handle Results
    return jsonify(new_event.to_dict()), 201

# TODO: Task 1 - Define the Problem
# Update the title of an existing event
@app.route("/events/<int:event_id>", methods=["PATCH"])
def update_event(event_id):
    # TODO: Task 2 - Design and Develop the Code
    data = request.get_json()
    new_title = data.get('title') if data else None

    if not new_title:
        return jsonify({"error": "Title is required for update"}), 400

    # TODO: Task 3 - Implement the Loop and Process Each Element
    # Loop through list to find matching event
    for event in events:
        if event.id == event_id:
            event.title = new_title # Update title
            return jsonify(event.to_dict()), 200

    # TODO: Task 4 - Return and Handle Results
    return jsonify({"error": "Event not found"}), 404
    

# TODO: Task 1 - Define the Problem
# Remove an event from the list
@app.route("/events/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):
    # TODO: Task 2 - Design and Develop the Code 
    # TODO: Task 3 - Implement the Loop and Process Each Element
    for event in events:
        if event.id == event_id:
            events.remove(event) #  Remove event from in-mem list
            return '', 204
        
    # TODO: Task 4 - Return and Handle Results
    return jsonify({"error": "Event not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
