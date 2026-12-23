# Website version of the Taxi Booking System.
# Run it with:  python web.py   then open http://127.0.0.1:5000 in your browser.
# It uses the same database functions as the Python menu (main.py).
import os
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash

from database.passwords import check_password
from database.connection import start_database
from database.db_customers import create_customer, get_customer_by_email, get_all_customers
from database.db_driver import create_driver, get_driver_by_email, get_driver_by_id, get_all_drivers
from database.db_admin import get_admin_by_email
from database.db_bookings import get_booking_by_customer, get_booking_by_driver, get_all_bookings
from database.db_cars import create_car, get_car_by_driver, update_car, get_all_cars
from database.db_payment import get_payment_by_booking, get_all_payments
from modules.booking import get_available_drivers, book_ride, pay_booking, cancel_booking, complete_booking
from modules.driver import set_driver_status
from modules.admin import assign_driver

app = Flask(__name__)
app.secret_key = os.urandom(24) # keeps logins private; everyone is logged out when the server restarts


# Pages decorated with @login_required("customer") can only be opened by a logged in customer, etc.
def login_required(role):
    def decorator(view):
        @wraps(view)
        def wrapper(*args, **kwargs):
            if session.get("role") != role:
                flash("Please log in first.", "error")
                return redirect(url_for("login"))
            return view(*args, **kwargs)
        return wrapper
    return decorator

# Show the (True/False, message) result from the booking functions
def show(result):
    ok, message = result
    flash(message, "success" if ok else "error")


# ---------- Log in / sign up ----------

@app.route("/")
def home():
    if session.get("role"):
        return redirect(url_for(session["role"]))
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        role = request.form.get("role")
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        # each lookup returns (id, name, ..., password) - password is the last column
        lookup = {"customer": get_customer_by_email, "driver": get_driver_by_email, "admin": get_admin_by_email}
        if role not in lookup:
            flash("Choose customer, driver or admin.", "error")
            return render_template("login.html")
        user = lookup[role](email)
        if not user or not check_password(user[-1], password):
            flash("Wrong email or password.", "error")
            return render_template("login.html", email=email, role=role)

        session.clear()
        session["role"] = role
        session["user_id"] = user[0]
        session["name"] = user[1]
        return redirect(url_for(role))
    return render_template("login.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        f = request.form
        role = f.get("role")
        name, email, password = f.get("name", "").strip(), f.get("email", "").strip(), f.get("password", "")
        if not name or not email or not password:
            flash("Name, email and password are required.", "error")
            return render_template("signup.html", form=f)

        if role == "customer":
            if get_customer_by_email(email):
                flash("This user is registered already!", "error")
                return render_template("signup.html", form=f)
            new_id = create_customer(name, email, f.get("phone", "").strip() or None, password)
        elif role == "driver":
            gender = f.get("gender")
            if gender not in ("Male", "Female", "Other"):
                flash("Choose a gender.", "error")
                return render_template("signup.html", form=f)
            if get_driver_by_email(email):
                flash("A driver with this email already exists.", "error")
                return render_template("signup.html", form=f)
            new_id = create_driver(name, email, gender, "available", f.get("vehicle_number", "").strip(), password)
        else:
            flash("Choose customer or driver.", "error")
            return render_template("signup.html", form=f)

        if new_id:
            flash("Account created! You can log in now.", "success")
            return redirect(url_for("login"))
        flash("Error creating account.", "error")
        return render_template("signup.html", form=f)
    return render_template("signup.html", form={})

@app.route("/logout")
def logout():
    if session.get("role") == "driver":
        set_driver_status(session["user_id"], "offline") # same as the Python menu
    session.clear()
    flash("Logged out.", "success")
    return redirect(url_for("login"))


# ---------- Customer ----------

@app.route("/customer")
@login_required("customer")
def customer():
    bookings = get_booking_by_customer(session["user_id"])
    paid = {b[0] for b in bookings if get_payment_by_booking(b[0])} # booking IDs that have a payment
    return render_template("customer.html", bookings=bookings, paid=paid, drivers=get_available_drivers())

@app.route("/customer/book", methods=["POST"])
@login_required("customer")
def customer_book():
    f = request.form
    driver_id = f.get("driver_id", "")
    if not driver_id.isdigit():
        flash("Choose a driver.", "error")
    else:
        show(book_ride(session["user_id"], int(driver_id), f.get("pickup", ""), f.get("dropoff", ""), f.get("gender", "any")))
    return redirect(url_for("customer"))

@app.route("/customer/pay/<int:booking_id>", methods=["POST"])
@login_required("customer")
def customer_pay(booking_id):
    try:
        amount = float(request.form.get("amount", ""))
    except ValueError:
        flash("Invalid amount.", "error")
        return redirect(url_for("customer"))
    show(pay_booking(session["user_id"], booking_id, request.form.get("method"), amount))
    return redirect(url_for("customer"))

@app.route("/customer/cancel/<int:booking_id>", methods=["POST"])
@login_required("customer")
def customer_cancel(booking_id):
    show(cancel_booking(booking_id, customer_id=session["user_id"]))
    return redirect(url_for("customer"))


# ---------- Driver ----------

@app.route("/driver")
@login_required("driver")
def driver():
    driver_id = session["user_id"]
    me = get_driver_by_id(driver_id) # (id, name, email, gender, status, vehicle_number, password)
    return render_template("driver.html", status=me[4] if me else "",
                           bookings=get_booking_by_driver(driver_id), car=get_car_by_driver(driver_id))

@app.route("/driver/complete/<int:booking_id>", methods=["POST"])
@login_required("driver")
def driver_complete(booking_id):
    show(complete_booking(session["user_id"], booking_id))
    return redirect(url_for("driver"))

@app.route("/driver/cancel/<int:booking_id>", methods=["POST"])
@login_required("driver")
def driver_cancel(booking_id):
    show(cancel_booking(booking_id, only_driver_id=session["user_id"]))
    return redirect(url_for("driver"))

@app.route("/driver/status", methods=["POST"])
@login_required("driver")
def driver_status():
    status = request.form.get("status")
    if status in ("available", "busy", "offline"):
        set_driver_status(session["user_id"], status)
        flash(f"Status updated to '{status}'", "success")
    return redirect(url_for("driver"))

@app.route("/driver/car", methods=["POST"])
@login_required("driver")
def driver_car():
    f = request.form
    name, color, plate = f.get("name", "").strip(), f.get("color", "").strip(), f.get("plate", "").strip()
    if not name:
        flash("Car name is required.", "error")
        return redirect(url_for("driver"))
    car = get_car_by_driver(session["user_id"])
    if car:
        ok = update_car(car[0], name, color, plate)
        flash("Car updated successfully" if ok else "Error updating car", "success" if ok else "error")
    else:
        ok = create_car(name, session["user_id"], color, plate)
        flash("Car registered successfully" if ok else "Error registering car", "success" if ok else "error")
    return redirect(url_for("driver"))


# ---------- Admin ----------

@app.route("/admin")
@login_required("admin")
def admin():
    return render_template("admin.html",
                           bookings=get_all_bookings(), customers=get_all_customers(),
                           drivers=get_all_drivers(), available=get_available_drivers(),
                           cars=get_all_cars(), payments=get_all_payments())

@app.route("/admin/assign/<int:booking_id>", methods=["POST"])
@login_required("admin")
def admin_assign(booking_id):
    driver_id = request.form.get("driver_id", "")
    if driver_id.isdigit():
        show(assign_driver(booking_id, int(driver_id)))
    else:
        flash("Choose a driver.", "error")
    return redirect(url_for("admin") + "#bookings")

@app.route("/admin/cancel/<int:booking_id>", methods=["POST"])
@login_required("admin")
def admin_cancel(booking_id):
    show(cancel_booking(booking_id))
    return redirect(url_for("admin") + "#bookings")


if __name__ == "__main__":
    if start_database():
        # 127.0.0.1 = only this computer can open the website
        app.run(host="127.0.0.1", port=5000, debug=False)
