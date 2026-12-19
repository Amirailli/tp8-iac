import os
import redis
from flask import Flask

app = Flask(__name__)
r = redis.Redis(host="redis", port=6379)

@app.route("/")
def index():
    visits = r.incr("visits")
    name = os.getenv("STUDENT_NAME", "student")
    return f"Hello {name}! This page has been visited {visits} times.\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
