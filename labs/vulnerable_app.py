from flask import Flask, request

app = Flask(__name__)

users = {"admin": "1234"}

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["username"]
        pwd = request.form["password"]

        if user in users and users[user] == pwd:
            return "Login success ✅"
        return "Login failed ❌"

    return '''
    <form method="POST">
        Username: <input name="username"><br>
        Password: <input name="password"><br>
        <button type="submit">Login</button>
    </form>
    '''

@app.route("/search")
def search():
    q = request.args.get("q")
    return f"Result: {q}"

if __name__ == "__main__":
    app.run(debug=True)
