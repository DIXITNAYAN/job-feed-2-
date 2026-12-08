"""GET /jobs?city=Pune&q=analyst[&fresher_only=false] -> JSON list, newest first."""
import os
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "jobs.json"))

@app.get("/")
def index():
    return jsonify({"usage": "GET /jobs?city=Pune&q=analyst[&fresher_only=false]"})

@app.get("/jobs")
def jobs():
    fresher_only = request.args.get("fresher_only", "true").lower() not in ("false", "0", "no")
    return jsonify(search(JOBS, city=request.args.get("city"),
                          role_contains=request.args.get("q"), fresher_only=fresher_only))

if __name__ == "__main__":
    app.run(debug=True)
