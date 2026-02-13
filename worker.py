from app import create_app
from rq import Worker

app = create_app()

if __name__ == "__main__":
    with app.app_context():
        worker = Worker([app.queue], connection=app.queue.connection)
        worker.work()
