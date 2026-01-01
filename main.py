import time
from celery import Celery
from flask import Flask, jsonify

# Flask
app = Flask(__name__)

# Celery
celery = Celery(
    app.name,
    broker = "redis://localhost:5268/0",
    backend = "redis://localhost:5268/0"
)

@celery.task
def greet():
    time.sleep(10)
    return "Hey There!!"
    
@app.route("/api")
def api():
    async_obj = greet.delay()
    return jsonify({"tid": async_obj.task_id})

@app.route("/status/<tid>")
def status(tid):
    async_obj = greet.AsyncResult(tid)
    
    if async_obj.ready():
        return jsonify({"data": async_obj.get()})
    else:
        return jsonify({"data": "processing"})
        
if __name__ == "__main__":
    app.run()