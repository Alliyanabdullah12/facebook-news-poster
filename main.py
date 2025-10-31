import os
import threading

from flask import Flask

from bot import run_scheduler, create_digest

app = Flask(__name__)


@app.route("/")
def hello_world():
    """Example Hello World route."""
    name = os.environ.get("NAME", "World")
    return f"Hello {name}!"


@app.route("/test-digest")
def test_digest():
    """Generates and displays the news digest."""
    digest = create_digest()
    return f"<pre>{digest}</pre>"


if __name__ == "__main__":
    # Start the scheduler in a background thread
    scheduler_thread = threading.Thread(target=run_scheduler)
    scheduler_thread.daemon = True
    scheduler_thread.start()

    app.run(debug=True, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
