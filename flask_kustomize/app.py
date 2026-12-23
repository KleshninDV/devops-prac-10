import os
import redis
from flask import Flask
import socket

app = Flask(__name__)
redis_host = os.environ.get('REDIS_HOST', 'redis')
env_name = os.environ.get('ENV', 'default')
cache = redis.Redis(host=redis_host, port=6379)

def get_hit_count():
    return cache.incr('hits')

@app.route('/')
def hello():
    count = get_hit_count()
    return f'Hello World ({env_name})! I have been seen {count} times. My name is: {socket.gethostname()}\n'
