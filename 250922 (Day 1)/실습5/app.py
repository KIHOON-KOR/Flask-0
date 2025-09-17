from flask import Flask, render_template, request


app = Flask(__name__)

@app.route("/")
def index():
    # TODO: index.html 반환
    pass

@app.route("/greet")
def greet():
    # TODO: URL에서 name 값 받아오기
    # name = ???
    # return render_template("greet.html", ???)
    pass


if __name__ == "__main__":
    app.run(debug=True)
