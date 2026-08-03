from flask import Flask
from tvesa.adapters.flask import Tvesa

app = Flask(__name__)
tvesa = Tvesa(app)

from .views import *
