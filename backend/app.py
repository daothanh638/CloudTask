import os

from flask_wtf.csrf import CSRFProtect
from flask import Flask, render_template, request, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.exc import IntegrityError
from sqlalchemy.engine import URL
from models import db, User, Task

app = Flask(__name__)

if os.environ.get("CLOUD_HTTPS") == "1":
    from werkzeug.middleware.proxy_fix import ProxyFix
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=0, x_proto=1)
    app.config["SESSION_COOKIE_SECURE"] = True


app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

csrf = CSRFProtect(app)

app.config["SQLALCHEMY_DATABASE_URI"] = URL.create(
    drivername="postgresql+psycopg",
    username=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
    host=os.environ["DB_HOST"],
    port=5432,
    database=os.environ["POSTGRES_DB"]
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/")
def home():

    if "user_id" not in session:
        return redirect(url_for("login"))

    status = request.args.get("status", "all")

    query = Task.query.filter_by(
        user_id=session["user_id"]
    )

    if status in ["pending", "completed"]:
        query = query.filter_by(status=status)

    tasks = query.order_by(Task.id.desc()).all()

    return render_template(
        "dashboard.html",
        username=session["username"],
        tasks=tasks,
        current_status=status
    )


@app.route("/health")
def health():
    try:
        db.session.execute(db.text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }, 200

    except Exception:
        db.session.rollback()
        app.logger.exception("Database connection failed")

        return {
            "status": "unhealthy",
            "database": "disconnected"
        }, 503
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not username or not email or not password:
            return "Vui lòng nhập đầy đủ thông tin!", 400

        if len(username) > 100 or len(email) > 150:
            return "Thông tin nhập quá dài!", 400

        if len(password) < 8:
            return "Mật khẩu phải có ít nhất 8 ký tự!", 400

        if password != confirm_password:
            return "Mật khẩu xác nhận không khớp!", 400

        new_user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password)
        )

        try:
            db.session.add(new_user)
            db.session.commit()

            return "Đăng ký tài khoản thành công!", 201

        except IntegrityError:
            db.session.rollback()

            return "Tên đăng nhập hoặc email đã tồn tại!", 409

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password_hash, password):

            session.clear()
            session["user_id"] = user.id
            session["username"] = user.username

            return redirect(url_for("home"))

        return "Tên đăng nhập hoặc mật khẩu không chính xác!", 401

    return render_template("login.html")

@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/tasks/add", methods=["POST"])
def add_task():

    if "user_id" not in session:
        return redirect(url_for("login"))

    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    due_date = request.form.get("due_date", "")

    if not title:
        return "Tên công việc không được để trống!", 400

    if len(title) > 200:
        return "Tên công việc quá dài!", 400

    from datetime import date

    try:
        due_date = date.fromisoformat(due_date) if due_date else None
    except ValueError:
        return "Ngày hoàn thành không hợp lệ!", 400

    new_task = Task(
        user_id=session["user_id"],
        title=title,
        description=description,
        due_date=due_date,
        status="pending"
    )

    db.session.add(new_task)
    db.session.commit()

    return redirect(url_for("home"))

@app.route("/tasks/toggle/<int:task_id>", methods=["POST"])
def toggle_task(task_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    task = Task.query.filter_by(
        id=task_id,
        user_id=session["user_id"]
    ).first_or_404()

    if task.status == "pending":
        task.status = "completed"
    else:
        task.status = "pending"

    db.session.commit()

    return redirect(url_for("home"))

@app.route("/tasks/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    task = Task.query.filter_by(
        id=task_id,
        user_id=session["user_id"]
    ).first_or_404()

    db.session.delete(task)
    db.session.commit()

    return redirect(url_for("home"))

@app.route("/tasks/edit/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    task = Task.query.filter_by(
        id=task_id,
        user_id=session["user_id"]
    ).first_or_404()

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        due_date = request.form.get("due_date", "")
        status = request.form.get("status", "pending")

        if not title or len(title) > 200:
            return "Tên công việc không hợp lệ!", 400

        if status not in ["pending", "completed"]:
            return "Trạng thái không hợp lệ!", 400

        from datetime import date

        try:
            due_date = date.fromisoformat(due_date) if due_date else None
        except ValueError:
            return "Ngày hoàn thành không hợp lệ!", 400

        task.title = title
        task.description = description
        task.due_date = due_date
        task.status = status

        db.session.commit()

        return redirect(url_for("home"))

    return render_template("edit_task.html", task=task)