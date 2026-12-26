
from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>TestPilot Demo Login</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #eef2f7;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }
        .container {
            background: white;
            padding: 35px;
            width: 320px;
            border-radius: 12px;
            box-shadow: 0 5px 20px #0002;
        }
        input {
            width: 100%;
            padding: 12px;
            margin: 10px 0;
            box-sizing: border-box;
        }
        button {
            width: 100%;
            padding: 12px;
            background: #2563eb;
            color: white;
            border: none;
            border-radius: 6px;
            cursor: pointer;
        }
        h2 {
            text-align: center;
        }
        #flash {
            margin-top: 15px;
            font-weight: bold;
            color: {{ color }};
        }
    </style>
</head>
<body>
    <div class="container">
        <h2>TestPilot</h2>
        <p>Demo Login Application</p>

        <form method="POST">
            <label for="username">Username</label>
            <input type="text" id="username"
                   name="username">

            <label for="password">Password</label>
            <input type="password" id="password"
                   name="password">

            <button type="submit">Login</button>
        </form>

        <div id="flash">{{ message }}</div>
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
@app.route("/login", methods=["GET", "POST"])
def login():

    message = ""
    color = "red"

    if request.method == "POST":

        username = request.form.get("username", "")
        password = request.form.get("password", "")

        # Intentional bug 1: Empty username accepted
        if username == "":
            message = "You logged into a secure area!"
            color = "green"

        # Intentional bug 2: Password not validated
        elif username == "tomsmith":
            message = "You logged into a secure area!"
            color = "green"

        else:
            message = "Your username is invalid!"

    return render_template_string(
        HTML,
        message=message,
        color=color
    )

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)