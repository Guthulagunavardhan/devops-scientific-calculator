from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import math
import os

app = Flask(__name__)
CORS(app)

# 📁 Path to frontend folder
FRONTEND_FOLDER = os.path.join(os.getcwd(), "frontend")


# ===================== API =====================
@app.route("/calculate", methods=["POST"])
def calculate():

    data = request.get_json()

    operation = data.get("operation")

    # safe conversion
    num1 = float(data.get("num1")) if data.get("num1") not in ["", None] else 0
    num2 = float(data.get("num2")) if data.get("num2") not in ["", None] else 0

    try:

        if operation == "add":
            result = num1 + num2

        elif operation == "subtract":
            result = num1 - num2

        elif operation == "multiply":
            result = num1 * num2

        elif operation == "divide":
            if num2 == 0:
                return jsonify({"error": "Division by zero"})
            result = num1 / num2

        elif operation == "power":
            result = math.pow(num1, num2)

        elif operation == "sqrt":
            result = math.sqrt(num1)

        elif operation == "sin":
            result = math.sin(math.radians(num1))

        elif operation == "cos":
            result = math.cos(math.radians(num1))

        elif operation == "tan":
            result = math.tan(math.radians(num1))

        elif operation == "log":
            result = math.log10(num1)

        elif operation == "exp":
            result = math.exp(num1)

        else:
            return jsonify({"error": "Invalid operation"})

        return jsonify({"result": result})

    except Exception as e:
        return jsonify({"error": str(e)})


# ===================== FRONTEND =====================

# Serve index.html
@app.route("/")
def serve_index():
    return send_from_directory(FRONTEND_FOLDER, "index.html")


# Serve static files (css, js)
@app.route("/<path:path>")
def serve_static(path):
    return send_from_directory(FRONTEND_FOLDER, path)


# ===================== RUN =====================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)