from flask import Flask, request, jsonify
from models import db, Book
from views import init_views

app = Flask(__name__)


app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///books.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)


with app.app_context():
    db.create_all()


init_views(app)



@app.route("/book", methods=["POST"])
def api_add_book():
    data = request.json
    if not data:
        return jsonify({"No data provided"}), 400

    existing = Book.query.filter_by(isbn=data.get("isbn")).first()
    if existing:
        return jsonify({"Book already exists"}), 400

    try:
        book = Book(**data)
        db.session.add(book)
        db.session.commit()
        return jsonify({"Book added successfully!"}), 201
    except Exception as e:
        return jsonify({f"Error: {str(e)}"}), 500

@app.route("/books", methods=["GET"])
def api_get_books():
    books = Book.query.all()
    return jsonify({
        "sms": "Fetched all books successfully.",
        "books": [book.to_dict() for book in books]
    }), 200

@app.route("/book/<isbn>", methods=["GET"])
def api_get_book(isbn):
    book = Book.query.filter_by(isbn=isbn).first()
    if book:
        return jsonify({
            "sms": "Book found.",
            "book": book.to_dict()
        }), 200
    else:
        return jsonify({"Book not found"}), 404

@app.route("/book/<isbn>", methods=["PUT"])
def api_update_book(isbn):
    data = request.json
    book = Book.query.filter_by(isbn=isbn).first()
    if book:
        book.name = data.get("name", book.name)
        book.publisher = data.get("publisher", book.publisher)
        book.price = data.get("price", book.price)
        db.session.commit()
        return jsonify({"Book updated successfully."}), 200
    else:
        return jsonify({"Book not found"}), 404

@app.route("/book/<isbn>", methods=["DELETE"])
def api_delete_book(isbn):
    book = Book.query.filter_by(isbn=isbn).first()
    if book:
        db.session.delete(book)
        db.session.commit()
        return jsonify({f"Book with ISBN {isbn} deleted."}), 200
    else:
        return jsonify({"Book not found"}), 404


if __name__ == '__main__':
    app.run(debug=True)
