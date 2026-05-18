from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Backend is running!"

@app.route('/api')
def api():
    return jsonify({"message": "Hello from Backend!"})


print("Registered routes:", app.url_map)
 
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)

