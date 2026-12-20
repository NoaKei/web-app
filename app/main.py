from flask import Flask, request, jsonify

app = Flask(__name__)
BUILD_TAG = "OLCANARY-PUB-60525daa4d3d"


@app.get("/health")
def health():
    return jsonify(ok=True, build=BUILD_TAG)


@app.get("/greet")
def greet():
    name = request.args.get("name", "world")
    return jsonify(message=f"hello {name}")
