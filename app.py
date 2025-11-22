from flask import Flask
import redis
import os

app = Flask(__name__)

# Variables de entorno para conectar a Redis
REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

# Cliente Redis
r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)

@app.route("/")
def index():
    try:
        visitas = r.incr("contador")
        return f"Hola desde Flask + Redis! Visitas: {visitas}"
    except Exception as e:
        return f"Error conectando a Redis: {e}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

