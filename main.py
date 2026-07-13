import threading
import webbrowser

from App import app,db


def open_browser():
    webbrowser.open("http://127.0.0.1:5000/admin")


if __name__ == "__main__":

    # Create tables if they don't exist
    with app.app_context():
        db.create_all()

    # Open browser after Flask starts
    threading.Timer(1.5, open_browser).start()

    # Start Flask
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )