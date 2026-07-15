from flask import Flask, render_template, url_for, redirect, request, flash
from .models import db, Task, User
from sqlalchemy import select, delete
from flask_login import login_required, current_user, login_user, logout_user
from werkzeug.security import generate_password_hash, check_password_hash


def init_route(app):
    #=========================================================auth==========================================================
    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if request.method == 'POST':
            new_username = request.form.get('username', '').strip()
            new_password = request.form.get('password', '').strip()
            stmt = select(User).where(User.username == new_username)
            user = db.session.execute(stmt).scalar_one_or_none()
            if user:
                flash('Username already exists!', 'error')
                return redirect(url_for('register'))
            else:
                new_user = User()
                new_user.username = new_username
                new_user.password = generate_password_hash(new_password)
                db.session.add(new_user)
                db.session.commit()
                flash('Register success!', 'success')
                return redirect(url_for('login'))
        return render_template('register.html')

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            username = request.form.get('username', '')
            password = request.form.get('password', '')
            stmt = select(User).where(User.username == username)
            user = db.session.execute(stmt).scalar_one_or_none()
            if user and check_password_hash(user.password, password):
                login_user(user)
                return redirect(url_for('home'))
            else:
                flash('Invalid username or password!', 'error')
                return redirect(url_for('login'))
        return render_template('login.html')

    @app.route('/logout')
    @login_required
    def logout():
        logout_user()
        return redirect(url_for('login'))

        



    #=========================================================app===========================================================
    @app.route('/')
    @login_required
    def home():
        stmt = select(Task).order_by(Task.id.desc()).where(Task.id_user == current_user.id)
        tasks = db.session.execute(stmt).scalars().all()
        return render_template('home.html', tasks = tasks)
    
    @app.route('/add', methods=['POST'])
    @login_required
    def add_task():
        new_title = request.form.get('title', '').strip()
        if new_title:
            flash('Add task success!', 'success')
            new_Task = Task()
            new_Task.title = new_title
            new_Task.id_user = current_user.id
            db.session.add(new_Task)
            db.session.commit()
        else:
            flash('please enter your task!', 'error')
        return redirect(url_for('home'))

    
    @app.route('/toggle/<int:id>', methods=['POST'])
    @login_required
    def status_task(id):
        stmt = select(Task).where(Task.id == id, Task.id_user == current_user.id)
        o_Task = db.session.execute(stmt).scalar_one_or_none()
        if o_Task:
            o_Task.completed = not o_Task.completed
            db.session.commit()
        return redirect(url_for('home'))

    @app.route('/delete/<int:id>', methods=['POST'])
    @login_required
    def delete_task(id):
        stmt = delete(Task).where(Task.id == id, Task.id_user == current_user.id)
        result = db.session.execute(stmt)
        db.session.commit()
        if result.rowcount > 0:
            flash('Delete task success!', 'success')
        else:
            flash('Task not found or unauthorized access.', 'error')
        return redirect(url_for('home'))
