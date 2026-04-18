
from flask import Flask, request, send_from_directory, jsonify, make_response, abort
from flask.helpers import send_file
import requests
import os
import logging
from dotenv import load_dotenv
load_dotenv()

# Instantiate Flask app and set the static folder to the client build directory
# This allows serving of static files after running 'npm run build' in the client directory
app = Flask(__name__, static_folder='../client/build',
            static_url_path='/customer_dops/')

# Retrieve the secret key from environment variables and set it as the app's secret key
# This key is used for encoding JSON Web Tokens (JWT)
SECRET_KEY = os.getenv("SECRET_KEY")
app.config['SECRET_KEY'] = SECRET_KEY

# Retrieve other environment variables needed for the app
COMPANY = os.getenv("COMPANY")
API_URL = os.getenv("API_URL")
PRIORITY_API_USERNAME = os.getenv("PRIORITY_API_USERNAME")
PRIORITY_API_PASSWORD = os.getenv("PRIORITY_API_PASSWORD")
REPORT_PATH = os.getenv("REPORT_PATH")

# Define the log file path and assert that the file exists
path = r"error.log"
assert os.path.isfile(path)

# Configure logging settings for the app
logging.basicConfig(filename=path, level=logging.DEBUG,
                    format='%(asctime)s %(message)s', datefmt='%m/%d/%Y %I:%M:%S %p')

# Log app start and completion messages
logging.info('Flask server started.')


# ------------------------------------------------ #
# API endpoints are defined starting from here     #
# ------------------------------------------------ #
# Returns index.html for every route that starts with / since we have a single page React application.
@app.route('/customer_dops/')
def index():
    return app.send_static_file('index.html')

# If user enters any route other than / inthe the URL, Flask returns index.html since we have a single page React application. Everything is rendered on index.html.


@app.errorhandler(404)
def not_found(e):
    return app.send_static_file('index.html')


@app.route('/customer_dops/userdata')
def get_Userinfo():
    r = requests.get(f"{API_URL}{COMPANY}/ZMED_CUSTPORTALUSERS?$filter=CUSTNAME eq 'C000072'", auth=(
        PRIORITY_API_USERNAME, PRIORITY_API_PASSWORD))
    return r.json()


# ------------------------------------------------ #
# API endpoints definition end here                #
# ------------------------------------------------ #