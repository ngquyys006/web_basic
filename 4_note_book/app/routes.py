from flask import Flask, request, redirect, url_for, render_template, flash
from .models import db, Note, User
from flask_login import current_user, login_required, login_user, logout_user
from werkzeug.security import check_password_hash, generate_password_hash
from sqlalchemy import select, delete

def create_route(app):
    #=============================================================================
    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if request.method == 'POST':
            username = request.form.get('username', '')
            password = request.form.get('password', '')
            stmt = select(User).where(User.username == username)
            user = db.session.execute(stmt).scalar()
            if user:
                flash("Tài khoản đã tồn tại!", 'error')
                return redirect(url_for('register'))
            else:
                new_user = User()
                new_user.username = username
                new_user.password = generate_password_hash(password)
                db.session.add(new_user)
                db.session.commit()
                flash('Đăng kí thành công', 'success')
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
                flash('Đăng nhập thành công)', 'success')
                return redirect(url_for('home'))
            else:
                flash('Đăng nhập thất bại', 'error')
                return redirect(url_for('login'))
        return render_template('login.html')
    @app.route('/logout')
    @login_required
    def logout():
        logout_user()
        flash('Đăng xuất thành công', 'success')
        return redirect(url_for('login'))
    #====================================================================
    @app.route('/', methods=['GET'])
    @login_required
    def home():
        stmt = select(Note.id, Note.title, Note.time).where(Note.user_id == current_user.id)
        result = db.session.execute(stmt).all()
        return render_template('home.html', notes=result)
    @app.route('/add', methods=['GET', 'POST'])
    @login_required
    def add_note():
        if request.method == 'POST':
            new_title = request.form.get('title', '')
            new_content = request.form.get('content', '')
            new_note = Note()
            new_note.title = new_title
            new_note.content = new_content
            new_note.user_id = current_user.id
            db.session.add(new_note)
            db.session.commit()
            flash('Thêm mới thành công', 'success')
            return redirect(url_for('home'))
        return render_template('add.html')
    @app.route('/note/<int:note_id>', methods=['GET', 'POST'])
    @login_required
    def ShowContent(note_id):
        stmt = select(Note).where(Note.user_id == current_user.id, Note.id == note_id)
        result = db.session.execute(stmt).scalar()
        return render_template('note.html', note=result)

    @app.route('/delete/<int:note_id>', methods=['GET', 'POST'])
    @login_required
    def delete_note(note_id):
        stmt = delete(Note).where(Note.user_id == current_user.id, Note.id == note_id)
        db.session.execute(stmt)
        db.session.commit()
        flash('Xóa thành công', 'success')
        return redirect(url_for('home'))
