## Use this file to complete the 'Web Services with Flask' task ##
from flask import Flask, request

app = Flask(__name__)


@app.route('/', methods=['GET'])
def index():
    name = request.args.get('name', type=str)
    if name is None:
        name = 'World'
    return f'Hello, {name}!'
