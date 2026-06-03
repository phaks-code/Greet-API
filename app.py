from routes import web
import logging 
import os
from flask import Flask 

def create_app():
    app=Flask(__name__)
    app.config["SECRET_KEY"]=os.environ.get("SECRET_KEY") or "dev_key"
    logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s|%(levelname)s|%(name)s|%(message)s"
            )
    app.register_blueprint(web,url_prefix="/")
    return app 

app=create_app()
if __name__=="__main__":
    app.run(debug=True)


