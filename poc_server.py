from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory store for incidents (for mock/demo purposes)
incidents = []
incident_id_counter = 1

@app.route('/api/incident', methods=['POST'])
def create_incident():
    global incident_id_counter
    data = request.get_json()
    # Basic validation
    if not data or 'short_description' not in data:
        return jsonify({'error': 'short_description is required'}), 400

    incident = {
        'id': incident_id_counter,
        'short_description': data['short_description'],
        'details': data.get('details', ''),
        'status': 'created'
    }
    incidents.append(incident)
    incident_id_counter += 1
    return jsonify({'result': incident}), 201

@app.route('/api/incident', methods=['GET'])
def list_incidents():
    return jsonify({'result': incidents}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)