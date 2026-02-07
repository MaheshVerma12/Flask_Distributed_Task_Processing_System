import os
from dotenv import load_dotenv
load_dotenv()

from app import create_app
from app import models

app = create_app()
os.environ['FLASK_APP'] = 'run.py'

if __name__ == "__main__":
    app.run(debug=True) 