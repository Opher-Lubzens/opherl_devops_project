from flask import Flask
import random,os,base64
from sqlalchemy import create_engine,text
app = Flask(__name__)
@app.route("/")
def helloworld():
        engine = create_engine("sqlite+pysqlite:///:memory:", echo=True)
        with engine.connect() as conn:
            conn.execute(text("CREATE TABLE some_table (x int)"))
            for i in range(1000):
                random.randint(1,1_000_000)
                conn.execute(
                             text("INSERT INTO some_table (x) VALUES(:x)"),[{"x":random.randint(1,1_000_000)}])
                conn.commit()
        print("hello, I got a request")
        return f"Hello World!,{os.environ['TEST_VAR']}, {os.environ['SECRET_VAR']}"
if __name__ == "__main__":
        print("entered app")
        app.run(host="0.0.0.0",debug=True)
