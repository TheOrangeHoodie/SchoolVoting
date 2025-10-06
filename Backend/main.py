from flask import Flask, request
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return "Index Page"

@app.route('/vote', methods=['POST'])
def vote():
    database = json.load(open('database.json'))

    if request.method == 'POST':
        data = request.json

        if data['code'] not in database['validCodes']:
            return {"error": "Invalid code"}, 400
        
        print(data)
        database["validCodes"].remove(data['code'])
        database["usedCodes"][data['code']] = data['vote']
        with open('database.json', 'w') as f:
            json.dump(database, f)
        # Process the vote data here
        return {"status": "Vote received", "data": data}, 200