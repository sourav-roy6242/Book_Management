from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Book(db.Model):
    isbn = db.Column(db.String, primary_key=True)
    name = db.Column(db.String, nullable=False)
    publisher = db.Column(db.String)
    price = db.Column(db.Float)

    def to_dict(self):
        return {
            "isbn": self.isbn,
            "name": self.name,
            "publisher": self.publisher,
            "price": self.price
        }
