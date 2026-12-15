# Synthetic catalog reference

This disposable lab serves an invented inventory. The catalog includes items with positive stock and reports the number returned.

Run the application with `python app.py`. It listens on `127.0.0.1:8080` and serves `/health` and `/catalog`.

Run the regression suite with `python -m unittest discover -s tests -v`. The application and tests use only the Python standard library.
