from flask import Flask, g, redirect, url_for, render_template
from flask_oidc import OpenIDConnect
from okta.client import Client as UserClient
from datetime import datetime
app = Flask(__name__)

app.config['OIDC_CLIENT_SECRETS'] = 'client_secrets.json'
app.config['OIDC_COOKIE_SECURE'] = False
app.config['OIDC_CALLBACK_ROUTE'] = '/oidc/callback'
app.config['OIDC_SCOPES'] = ['openid', 'email', 'profile']
app.config['SECRET_KEY'] = '{{ LONG_RANDOM_STRING }}' 
oidc = OpenIDConnect(app)

client_config = {
    'orgUrl': "https://trial-6956368.okta.com",  
    'token': "00mT_uE8tRN4Fq7UQ3EbByoOuAMzHw53YDTDQPR8XF"
    }

okta_client = UserClient(client_config)

@app.before_request
def inject_user_on_each_request():
    if oidc.user_loggedin:
        g.user = okta_client.get_user(oidc.user_getfield('sub'))
    else:
        g.user = None

@app.route('/')
def index():
    if oidc.user_loggedin:
        return redirect(url_for('.dashboard'))
    else:
        return render_template('index.html')

@app.route('/dashboard')
@oidc.require_login
def dashboard():
    return render_template('dashboard.html')
    
@app.route('/login')
@oidc.require_login
def login():
    return redirect(url_for('.dashboard'))

@app.route('/logout')
def logout():
    oidc.logout()
    return render_template('logout.html')

     
if __name__ == '__main__':
    app.run(debug=True) 


