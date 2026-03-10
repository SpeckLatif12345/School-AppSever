from flask import Flask
from flask_cors import CORS
from sql_alchemy_initialize import db
from config import Config



app = Flask(__name__)
CORS(app)
app.config.from_object(Config)

# passing app instance to db
db.init_app(app)


from  App import routes, models