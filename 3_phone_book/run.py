from app import create_app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='192.168.1.229', port=5000)