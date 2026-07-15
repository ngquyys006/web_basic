from flask import render_template, redirect, url_for, request, jsonify, flash
from sqlalchemy import select, delete, func
from sqlalchemy.orm import selectinload
from .models import db, Products, Vote, User
from flask_login import login_required, current_user, login_user, logout_user
from werkzeug.security import generate_password_hash, check_password_hash


def route_app(app):
    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if request.method == 'POST':
            username = request.form.get('username')
            password = request.form.get('password')
            stmt = select(User).where(User.username == username)
            user = db.session.execute(stmt).scalars().first()
            if user:
                flash('tài khoản đã tồn tại', 'error')
            else:
                new_user = User()
                new_user.username = username
                new_user.password = generate_password_hash(password)
                db.session.add(new_user)
                db.session.commit()
                return redirect(url_for('login'))
        return render_template('register.html')
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            username = request.form.get('username')
            password = request.form.get('password')
            stmt = select(User).where(User.username == username)
            user = db.session.execute(stmt).scalars().one_or_none()
            if not user:
                flash('tài khoản mật khẩu không đúng', 'error')
                return redirect(url_for('login'))
            else:
                if check_password_hash(user.password, password):
                    login_user(user)
                    if username == 'admin':
                        return redirect(url_for('admin'))
                    else:
                        return redirect(url_for('index'))
                else:
                    flash('tài khoản mật khẩu không đúng', 'error')
                    return redirect(url_for('login'))
        return render_template('login.html')
    @app.route('/logout')
    @login_required
    def logout():
        logout_user()
        return redirect(url_for('login'))



    #====================================================================================
    @app.route('/admin', methods=['GET', 'POST'])
    @login_required
    def admin():
        if current_user.username == 'admin':
            stmt = select(Products)
            products = db.session.execute(stmt).scalars().all()
            return render_template('admin.html', products=products)
        return redirect(url_for('index'))    
    
    @app.route('/admin/add_product', methods=['POST', 'GET'])
    @login_required
    def add_product():
        if current_user.username == 'admin':
            if request.method == 'POST':
                name = request.form.get('name')
                stmt = select(Products).where(Products.name == name)
                product = db.session.execute(stmt).scalars().first()
                if product:
                    flash('sản phẩm đã tồn tại', 'error')
                    return redirect(url_for('add_product'))
                else:
                    new_product = Products()
                    new_product.name = name
                    db.session.add(new_product)
                    db.session.commit()
                    flash('đã thêm thành công', 'success')
                    return redirect(url_for('add_product'))
            return render_template('add_product.html')
        return redirect(url_for('index'))
    @app.route('/admin/delete_product/<int:id>', methods=['POST'])
    @login_required
    def delete_product(id):
        if current_user.username == 'admin':
            stmt_votes = delete(Vote).where(Vote.product_id == id)
            db.session.execute(stmt_votes)
            db.session.commit()
            stmt = delete(Products).where(Products.id == id)
            db.session.execute(stmt)
            db.session.commit()
            flash('đã xóa thành công', 'success')
            return redirect(url_for('admin'))
        return redirect(url_for('index'))
    

    @app.route('/')
    @login_required
    def index():
        stmt1 = select(Products)
        products = db.session.execute(stmt1).scalars().all()
        result_vote = []
        for product in products:
            result_vote.append(
                {
                    'product': product,
                    'total_votes': len(product.votes),
                    'description': [vote.description for vote in product.votes]
                }
            )
        stmt2 = select(Vote)
        votes = db.session.execute(stmt2).scalars().all()
        result_description = []
        for vote in votes:
            result_description.append(
                {
                    'username': vote.user.username,
                    'description': vote.description
                }
            )
        return render_template('index.html', result_vote=result_vote, result_description=result_description)

    @app.route('/add/<int:id>', methods=['POST'])
    @login_required
    def add_vote(id):
        if request.method == 'POST':
            addr = request.remote_addr
            stmt1 = select(func.count(Vote.id).label('total')).where(Vote.addr == addr)
            total_ip = db.session.execute(stmt1).scalar() or 0

            stmt2 = select(Vote).where(current_user.id == Vote.user_id, Vote.product_id == id)
            voted = db.session.execute(stmt2).first()

            if total_ip <= 10 and not voted:
                new_description = request.form.get('description')
                stmt3 = select(Products).where(Products.id == id)
                product = db.session.execute(stmt3).scalars().first()
                if product:
                    new_vote = Vote()
                    new_vote.product_id = id
                    new_vote.user_id = current_user.id
                    new_vote.description = new_description
                    new_vote.addr = addr
                    db.session.add(new_vote)
                    db.session.commit()
                    flash('đã bình chọn thành công', 'success')
            else:
                flash('Phát hiện bình chọn quá nhiều lần!!!!', 'error')
            return redirect(url_for('index'))
        return redirect(url_for('index'))
    @app.route('/delete_vote/<int:id>', methods=['POST'])
    @login_required
    def delete_vote(id):
        stmt = select(Vote).where(Vote.product_id == id, Vote.user_id == current_user.id)
        vote_to_delete = db.session.execute(stmt).scalar_one_or_none()
        if vote_to_delete:
            db.session.delete(vote_to_delete)
            db.session.commit()
            flash('đã xóa thành công', 'success')
        else:
            flash('Bạn chưa bình chọn sản phẩm này', 'error')
        return redirect(url_for('index'))