from flask import Flask, request, jsonify, render_template
from database import log

app = Flask(__name__)
log.init()

#logs data to database
@app.route('/add-record', methods=['POST'])
def add_record():
    data = request.get_json()

    try:
        if data['type'] == 'ejection':
            if log.insert(data['time'], data['date']) != 'success': 
                raise Exception('Error inserting to table')
            print('posted at ejection log')
        else:
            log.insert(data['time'], data['date'])
            print('posted at discoloration log')

        return jsonify({"status": "success", "message": "Record received"}), 200
    except Exception as e:
        print('Error: ', e)
        return jsonify({"status": "failed", "message": "Record not received"}), 400
    finally: 
        print(data)

@app.route('/fetch-data')
def fetch():
    pass 

@app.route('/')
def home():
    return "hello world"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)