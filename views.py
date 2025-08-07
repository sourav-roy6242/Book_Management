from flask import render_template, request
from models import db, Book

def init_views(app):
    @app.route("/")
    def home():
        return render_template("login.html")

    @app.route("/validate")
    def validate():
        username = request.args.get('lid')
        password = request.args.get('pwd')
        if username == "admin" and password == "12345":
            return render_template('success.html', username=username)
        else:
            return render_template("fail.html", username=username)

    @app.route("/add")
    def add():
        return render_template("addbookpage.html")

    @app.route("/addbook")
    def addbook():
        isbn = request.args.get('isbn')
        name = request.args.get('name')
        publisher = request.args.get('publisher')
        price = request.args.get('price')

        book = Book(isbn=isbn, name=name, publisher=publisher, price=float(price))
        db.session.add(book)
        db.session.commit()
        return render_template('success.html')

    @app.route("/display")
    def display():
        books = Book.query.all()
        return render_template("display.html", books=books)

    @app.route("/search", methods=["GET", "POST"])
    def search():
        result = None
        if request.method == "POST":
            isbn = request.form.get("isbn")
            result = Book.query.filter_by(isbn=isbn).first()
        return render_template("search.html", result=result)

    @app.route("/delete", methods=["GET", "POST"])
    def delete():
        message = ""
        if request.method == "POST":
            isbn = request.form.get("isbn")
            book = Book.query.filter_by(isbn=isbn).first()
            if book:
                db.session.delete(book)
                db.session.commit()
                message = f"Book with ISBN {isbn} deleted successfully."
            else:
                message = f"No book found with ISBN {isbn}."
        return render_template("delete.html", message=message)
