from flask import Flask
import socket

app = Flask(__name__)

# Get hostname safely
hostname = socket.gethostname()

# SAFE IP ADDRESS DETECTION FOR AWS FARGATE + LOCAL
try:
    # For AWS Fargate: "localhost" always resolves correctly
    ip_address = socket.gethostbyname("localhost")
except:
    ip_address = "Unavailable"


@app.route('/')
def hello_cloud():
    return 'Welcome to Koti Final Test API Server'


@app.route('/host')
def host_name():
    return hostname


@app.route('/ip')
def host_ip():
    return ip_address


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
