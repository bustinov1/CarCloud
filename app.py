
import os
from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Підключення бази даних
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get(
    "DATABASE_URL",
    "sqlite:///cars.db"
)

# Коригування адреси PostgreSQL
# Налаштування драйвера PostgreSQL
if app.config["SQLALCHEMY_DATABASE_URI"].startswith("postgres://"):
    app.config["SQLALCHEMY_DATABASE_URI"] = (
        app.config["SQLALCHEMY_DATABASE_URI"].replace(
            "postgres://", "postgresql+psycopg2://", 1
        )
    )

elif app.config["SQLALCHEMY_DATABASE_URI"].startswith("postgresql://"):
    app.config["SQLALCHEMY_DATABASE_URI"] = (
        app.config["SQLALCHEMY_DATABASE_URI"].replace(
            "postgresql://", "postgresql+psycopg2://", 1
        )
    )

db = SQLAlchemy(app)


# Модель автомобіля
class Car(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    brand = db.Column(db.String(100), nullable=False)
    model = db.Column(db.String(100), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)


# Створення таблиці
with app.app_context():
    db.create_all()


# Головна сторінка
@app.route("/")
def index():
    cars = Car.query.all()
    return render_template("index.html", cars=cars)


# Додавання автомобіля
@app.route("/add", methods=["POST"])
def add_car():
    brand = request.form.get("brand", "").strip()
    model = request.form.get("model", "").strip()
    year = request.form.get("year", type=int)
    price = request.form.get("price", type=float)

    if brand and model and year and 1886 <= year <= 2100 and price is not None and price >= 0:
        car = Car(
            brand=brand,
            model=model,
            year=year,
            price=price
        )

        db.session.add(car)
        db.session.commit()

    return redirect("/")


# Видалення автомобіля
@app.route("/delete/<int:car_id>")
def delete_car(car_id):
    car = db.session.get(Car, car_id)

    if car:
        db.session.delete(car)
        db.session.commit()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
