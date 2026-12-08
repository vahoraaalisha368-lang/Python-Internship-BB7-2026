from flask import Flask, render_template

app = Flask(__name__)

@app.route("http://127.0.0.1:5000")
def profile():

    name = "Aalisha"
    age = 20

    languages = ["Python", "Java", "HTML"]

    return render_template(
        "profile.html",
        name=name,
        age=age,
        languages=languages
    )

if __name__ == "__main__":
    app.run(debug=True)