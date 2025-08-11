from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to the Flask app!"

@app.route('/api', methods=['GET'])
def api():
    return jsonify({
        'message': 'This is a simple API endpoint!',
        'status': 'success'
    })

@app.route('/api/post', methods=['POST'])
def post_data():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    return jsonify({
        'message': 'Data received successfully!',
        'your_data': data
    }), 200

if __name__ == '__main__':
    # Listen on all interfaces and allow container access
    app.run(host='0.0.0.0', port=5000, debug=True)
