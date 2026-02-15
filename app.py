from flask import Flask
from redis import Redis

app = Flask(__name__)
redis = Redis(host='db', port=6379)

@app.route('/')
def hello():
    count = redis.incr('hits')
    return f'¡Hola! Esta página ha sido vista {count} veces.'

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
