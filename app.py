from flask import Flask, request
import requests

app = Flask(__name__)

YANDEX_URL = "https://functions.yandexcloud.net/d4e5nblq0sgrgg72q2p8"

@app.route('/tenderland-webhook', methods=['POST', 'GET'])
def proxy():
    if request.method == 'GET':
        return 'OK', 200
    
    resp = requests.post(YANDEX_URL, json=request.json, timeout=30)
    return resp.text, resp.status_code

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
