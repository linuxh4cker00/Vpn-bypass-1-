from flask import Flask, request, render_template, jsonify
import requests

app = Flask(__name__)

def get_ip_info(ip):
    try:
        url = f"http://ip-api.com/json/{ip}"
        res = requests.get(url).json()
        return res
    except:
        return {"status": "fail", "message": "Could not fetch IP info"}

@app.route("/")
def home():
    user_ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    user_agent = request.headers.get('User-Agent')
    ip_data = get_ip_info(user_ip)

    return render_template("index.html", 
                           ip=user_ip, 
                           user_agent=user_agent, 
                           ip_data=ip_data)

@app.route("/api/details")
def api_details():
    user_ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    user_agent = request.headers.get('User-Agent')
    ip_data = get_ip_info(user_ip)

    return jsonify({
        "ip": user_ip,
        "user_agent": user_agent,
        "ip_data": ip_data
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
