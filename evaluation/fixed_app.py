from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>TestPilot Demo Login</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #eef2f7;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            margin: 0;
        }

        .container {
            background: white;
            padding: 40px;
            width: 350px;
            border-radius: 12px;
            box-shadow: 0 5px 20px rgba(0, 0, 0, 0.1);
        }

        h1 {
            text-align: center;
            margin-bottom: 20px;
        }

        label {
            display: block;
            margin-bottom: 8px;
        }

        input {
            width: 100%;
            padding: 12px;
            margin-bottom: 12px;
            border: 1px solid #999;
            box-sizing: border-box;
            font-size: 16px;
        }

        button {
            width: 100%;
            padding: 14px;
            background-color: #2563eb;
            color: white;
            border: none;
            border-radius: 6px;
            cursor: pointer;
            font-size: 16px;
        }

        button:hover {
            background-color: #1d4ed8;
        }

        #flash {
            margin-top: 20px;
            padding: 10px;
            font-weight: bold;
            text-align: center;
        }
    </style>
</head>

<body>

    <div class="container">

        <h1>TestPilot</h1>

        <p>Demo Login Application</p>

        <form method="POST" action="/login">

            <label for="username">Username</label>

            <input
                type="text"
                id="username"
                name="username"
            >

            <label for="password">Password</label>

            <input
                type="password"
                id="password"
                name="password"
            >

            <button type="submit">Login</button>

        </form>

        {% if message %}
            <div id="flash" style="color: {{ color }};">
                {{ message }}
            </div>
        {% endif %}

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

        # Correct authentication logic
        if username != "tomsmith":
            message = "Your username is invalid!"
            color = "red"

        elif password != "SuperSecretPassword!":
            message = "Your password is invalid!"
            color = "red"

        else:
            message = "You logged into a secure area!"
            color = "green"

    return render_template_string(
        HTML,
        message=message,
        color=color
    )


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )