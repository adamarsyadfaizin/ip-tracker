from flask import Flask, request, redirect
from datetime import datetime

app = Flask(__name__)

LOG_FILE = "log.txt"

@app.route("/")
def track():
    ip = request.headers.get("X-Forwarded-For", request.remote_addr).split(",")[0]
    user_agent = request.headers.get('User-Agent')
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_data = f"{time} | IP: {ip} | UA: {user_agent}\n"

    with open(LOG_FILE, "a") as f:
        f.write(log_data)

    return redirect("https://google.com")

if __name__ == "__main__":
    app.run(host="0.0.0.0")