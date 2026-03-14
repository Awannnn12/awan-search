from flask import Flask,render_template,request
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search")
def search():

    query = request.args.get("q").lower()

    conn = sqlite3.connect("edinburgh.db")
    c = conn.cursor()

    c.execute("SELECT keyword,title,content FROM info")
    rows=c.fetchall()

    result=None

    for row in rows:
        if row[0] in query:
            result=row

    conn.close()

    return render_template("result.html",result=result,query=query)

if __name__=="__main__":
    app.run(debug=True)