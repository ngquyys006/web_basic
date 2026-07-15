from flask import Flask, redirect, url_for, render_template, request, flash
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy import select, delete
from .models import db, Expense, User


def route_app(app):
    #=============================================Login & register & logout==========================
    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if request.method == 'POST':
            username = request.form.get('username', '')
            password = request.form.get('password', '')
            stmt = select(User).where(User.username == username)
            user = db.session.execute(stmt).scalar()
            if user:
                flash('Username already exists!!!', 'error')
                return redirect(url_for('register'))
            else:
                new_user = User()
                new_user.username = username
                new_user.password = generate_password_hash(password, method='pbkdf2:sha256')
                db.session.add(new_user)
                db.session.commit()
                flash('Register success!!!', 'success')
                return redirect(url_for('login'))
        return render_template('register.html')
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            username = request.form.get('username', '')
            password = request.form.get('password', '')
            stmt = select(User).where(User.username == username)
            user = db.session.execute(stmt).scalar()
            if user and check_password_hash(user.password, password):
                login_user(user)
                flash('Login success!!!', 'success')
                return redirect(url_for('home'))
            else:
                flash('Invalid username or password!!!', 'error')
                return redirect(url_for('login'))
        return render_template('login.html')
    @app.route('/logout')
    @login_required
    def logout():
        logout_user()
        flash('Logout success!!!', 'success')
        return redirect(url_for('login'))



    #=============================================Route==============================================
    @app.route('/', methods=['GET'])
    @login_required
    def home():
        stmt = select(Expense).where(Expense.user_id == current_user.id).order_by(Expense.date.desc())
        expenses = db.session.execute(stmt).scalars().all()
        return render_template('home.html', expenses = expenses)
        
    @app.route('/add', methods=['POST'])
    @login_required
    def add():
        n_amount = request.form.get('amount', '')
        n_description = request.form.get('description', '')
        if n_amount and n_description:
            newExpense = Expense()
            newExpense.amount = float(n_amount)
            newExpense.description = n_description
            newExpense.user_id = current_user.id
            db.session.add(newExpense)
            db.session.commit()
            flash('Add expense success!!!', 'success')
            return redirect(url_for('home'))
        else:
            flash('Please enter infomation!!!', 'error')
        return redirect(url_for('home'))
        
    @app.route('/delete/<int:id>')
    @login_required
    def delete_expense(id):
        stmt = delete(Expense).where(Expense.id == id, Expense.user_id == current_user.id)
        db.session.execute(stmt)
        db.session.commit()
        flash('delete expense success!!!', 'success')
        return redirect(url_for('home'))
        