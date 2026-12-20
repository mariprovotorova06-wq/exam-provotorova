import os
from flask import Flask
import redis

app = Flask(__name__)
app.json.ensure_ascii = False
db = redis.Redis(host="redis", port=6379)

@app.get("/")
def counter():
    return {
        "student": os.getenv("STUDENT_NAME", "ФИО"),
        "number": os.getenv("STUDENT_ID", "0"),
        "visits": db.incr("visits")
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)