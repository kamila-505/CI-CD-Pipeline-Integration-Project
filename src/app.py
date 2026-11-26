from flask import Flask, jsonify

app = Flask(__name__)

# Create "/" homepage endpoint
@app.get("/")
def home():
    return jsonify({"message": "Welcome!",
                    "status": "running"
                    }), 200

# Create the "/health" endpoint
@app.get("/health")
def health():
    return jsonify({
        "status": "healthy"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000) # Nginx and Flask will be implemented in separate containers
