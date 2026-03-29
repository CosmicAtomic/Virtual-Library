from flask import Flask, render_template, request, redirect, url_for
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, Float, String
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)



class Base(DeclarativeBase):
    pass


app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///books-collection.db"
#Create extension
db = SQLAlchemy(model_class=Base)
db.init_app(app)

#Create table
class Book(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(250), unique=True, nullable= False)
    author: Mapped[str] = mapped_column(String(250), nullable= False)
    rating: Mapped[float] = mapped_column(Float, nullable= False)

#Create table schema in the database. Requires application context.
with app.app_context():
    db.create_all()



 

@app.route('/')
def home():
    with app.app_context():
        all_books = db.session.execute(db.select(Book).order_by(Book.title)).scalars().all()
        return render_template("index.html", books=all_books)

 
@app.route("/add", methods = ["POST", "GET"])
def add():
    if request.method == "POST": 
        with app.app_context():
            new_book = Book(
                title= request.form["title"],
                author = request.form["author"],
                rating = request.form["rating"] 
            )
            db.session.add(new_book)
            db.session.commit()

        return redirect(url_for('home'))
    return render_template("add.html")


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_rating(id):
    book_id = id
    if request.method == "POST":
        with app.app_context():
            book_to_update = db.get_or_404(Book, book_id)
            book_to_update.rating = request.form["rating"]
            db.session.commit()
            return redirect(url_for('home'))
    with app.app_context():
        book_to_edit = db.get_or_404(Book, book_id)
        return render_template("edit.html", book = book_to_edit)

@app.route('/delete')
def delete():
    book_id = request.args.get('id')
    with app.app_context():
        book_to_delete = db.get_or_404(Book, book_id)
        db.session.delete(book_to_delete)
        db.session.commit()
        return redirect(url_for('home'))



if __name__ == "__main__":
    app.run(debug=True)

