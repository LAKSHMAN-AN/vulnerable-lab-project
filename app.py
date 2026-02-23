from flask import Flask, render_template, request
import datetime

app = Flask(__name__)

risk_score = 0
logs = []

@app.route("/", methods=["GET", "POST"])
def home():
    global risk_score, logs
    
    message = ""
    
    if request.method == "POST":
        user_input = request.form["input"]

        # Simple attack detection
        if "' OR" in user_input or "<script>" in user_input:
            risk_score += 40
            logs.append(f"[{datetime.datetime.now()}] Attack Detected!")
            message = "⚠️ Threat Detected!"
        else:
            logs.append(f"[{datetime.datetime.now()}] Normal Input")
            message = "✅ Safe Input"

    return render_template("index.html", 
                           message=message,
                           risk=risk_score,
                           logs=logs)

if __name__ == "__main__":
    app.run(debug=True)
