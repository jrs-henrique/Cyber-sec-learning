from flask import Flask
from flask.sessions import SecureCookieSessionInterface

app = Flask(__name__)
app.secret_key = "dev"

s = SecureCookieSessionInterface().get_signing_serializer(app)
print(s.dumps({"user": "admin"}))
