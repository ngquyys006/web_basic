from flask import Flask, redirect, url_for, render_template, request, flash
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy import select, delete
from .models import db, User, Phonebook

def route_app(app):
    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if request.method == 'POST':
            username = request.form.get('username', '')
            password = request.form.get('password', '')
            stmt = select(User).where(User.username == username)
            user = db.session.execute(stmt).scalar()
            if user:
                flash("User already exists!", 'error')
                return redirect(url_for('register'))
            else:
                new_user = User()
                new_user.username = username
                new_user.password = generate_password_hash(password)
                db.session.add(new_user)
                db.session.commit()
                flash('Register successful', 'success')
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
    
    @app.route('/', methods=['GET'])
    @login_required
    def home():
        stmt = select(Phonebook).where(Phonebook.user_id == current_user.id)
        s = request.args.get('search')
        if s:
            stmt = stmt.where(Phonebook.name.ilike(f'%{s}%'))
        phones = db.session.execute(stmt).scalars().all()
        return render_template('home.html', phones=phones)

    @app.route('/add', methods=['GET', 'POST'])
    @login_required
    def add():
        if request.method == 'POST':
            new_name = request.form.get('name', '')
            new_phone = request.form.get('phone', '')
            stmt = select(Phonebook).where(Phonebook.user_id == current_user.id, Phonebook.name.ilike(f'{new_name}'))
            old_contact = db.session.execute(stmt).first()
            if old_contact:
                flash('A contact with that name already exists!', 'error')
                return redirect(url_for('home'))
            else:
                new_contact = Phonebook()
                new_contact.name = new_name
                new_contact.phone = new_phone
                new_contact.user_id = current_user.id
                db.session.add(new_contact)
                db.session.commit()
                flash('add new contact success!', 'success')
                return redirect(url_for('home'))
    @app.route('/delete/<int:contact_id>')
    @login_required
    def delete_contact(contact_id):
        stmt = delete(Phonebook).where(Phonebook.user_id == current_user.id, Phonebook.id == contact_id)
        db.session.execute(stmt)
        db.session.commit()
        flash('delete old contact success!', 'success')
        return redirect(url_for('home'))