{\rtf1\ansi\ansicpg1251\cocoartf2639
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fnil\fcharset0 HelveticaNeue;\f1\fnil\fcharset0 HelveticaNeue-Italic;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\deftab560
\pard\pardeftab560\slleading20\partightenfactor0

\f0\fs26 \cf0 \
from flask import Flask, render_template_string, request, redirect, url_for\
from flask_sqlalchemy import SQLAlchemy\
import requests\
import datetime\
\
app = Flask(__name__)\
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///weather.db'\
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False\
db = SQLAlchemy(app)\
\
API_KEY = '\uc0\u1042 \u1040 \u1064 _API_\u1050 \u1051 \u1070 \u1063 _\u1054 \u1058 _OPENWEATHERMAP'  
\f1\i # \uc0\u1079 \u1072 \u1084 \u1077 \u1085 \u1080 \u1090 \u1077  \u1085 \u1072  \u1074 \u1072 \u1096  \u1082 \u1083 \u1102 \u1095 
\f0\i0 \
\
class Weather(db.Model):\
    id = db.Column(db.Integer, primary_key=True)\
    city = db.Column(db.String(100), nullable=False)\
    temperature = db.Column(db.Float, nullable=False)\
    description = db.Column(db.String(100), nullable=False)\
    humidity = db.Column(db.Integer, nullable=False)\
    date = db.Column(db.DateTime, default=datetime.datetime.utcnow)\
\
db.create_all()\
\
HTML = '''\
<!doctype html>\
<title>\uc0\u1055 \u1086 \u1075 \u1086 \u1076 \u1072  \u1074  \u1075 \u1086 \u1088 \u1086 \u1076 \u1077 </title>\
<h1>\uc0\u1059 \u1079 \u1085 \u1072 \u1090 \u1100  \u1087 \u1086 \u1075 \u1086 \u1076 \u1091 </h1>\
<form method="post">\
  <input type="text" name="city" placeholder="\uc0\u1042 \u1074 \u1077 \u1076 \u1080 \u1090 \u1077  \u1075 \u1086 \u1088 \u1086 \u1076 " required>\
  <input type="submit" value="\uc0\u1055 \u1086 \u1082 \u1072 \u1079 \u1072 \u1090 \u1100  \u1087 \u1086 \u1075 \u1086 \u1076 \u1091 ">\
</form>\
\{% if weather %\}\
  <h2>\uc0\u1055 \u1086 \u1075 \u1086 \u1076 \u1072  \u1074  \{\{ weather.city \}\}:</h2>\
  <ul>\
    <li>\uc0\u1058 \u1077 \u1084 \u1087 \u1077 \u1088 \u1072 \u1090 \u1091 \u1088 \u1072 : \{\{ weather.temperature \}\} \'b0C</li>\
    <li>\uc0\u1054 \u1087 \u1080 \u1089 \u1072 \u1085 \u1080 \u1077 : \{\{ weather.description \}\}</li>\
    <li>\uc0\u1042 \u1083 \u1072 \u1078 \u1085 \u1086 \u1089 \u1090 \u1100 : \{\{ weather.humidity \}\} %</li>\
    <li>\uc0\u1044 \u1072 \u1090 \u1072 : \{\{ weather.date.strftime('%Y-%m-%d %H:%M:%S') \}\}</li>\
  </ul>\
\{% elif error %\}\
  <p style="color:red;">\{\{ error \}\}</p>\
\{% endif %\}\
\
<h2>\uc0\u1048 \u1089 \u1090 \u1086 \u1088 \u1080 \u1103  \u1079 \u1072 \u1087 \u1088 \u1086 \u1089 \u1086 \u1074 :</h2>\
<ul>\
\{% for w in history %\}\
  <li>\{\{ w.date.strftime('%Y-%m-%d %H:%M:%S') \}\} \'97 \{\{ w.city \}\}: \{\{ w.temperature \}\}\'b0C, \{\{ w.description \}\}, \{\{ w.humidity \}\}%</li>\
\{% endfor %\}\
</ul>\
'''\
\
def get_weather(city):\
    url = f'https://api.openweathermap.org/data/2.5/weather?q=\{city\}&appid=\{API_KEY\}&units=metric&lang=ru'\
    r = requests.get(url)\
    if r.status_code != 200:\
        return None\
    data = r.json()\
    return \{\
        'city': data['name'],\
        'temperature': data['main']['temp'],\
        'description': data['weather'][0]['description'],\
        'humidity': data['main']['humidity']\
    \}\
\
@app.route('/', methods=['GET', 'POST'])\
def index():\
    weather = None\
    error = None\
    if request.method == 'POST':\
        city = request.form['city']\
        data = get_weather(city)\
        if data:\
            weather = Weather(\
                city=data['city'],\
                temperature=data['temperature'],\
                description=data['description'],\
                humidity=data['humidity']\
            )\
            db.session.add(weather)\
            db.session.commit()\
        else:\
            error = '\uc0\u1043 \u1086 \u1088 \u1086 \u1076  \u1085 \u1077  \u1085 \u1072 \u1081 \u1076 \u1077 \u1085  \u1080 \u1083 \u1080  \u1086 \u1096 \u1080 \u1073 \u1082 \u1072  \u1089 \u1077 \u1088 \u1074 \u1080 \u1089 \u1072 .'\
    history = Weather.query.order_by(Weather.date.desc()).limit(10).all()\
    return render_template_string(HTML, weather=weather, error=error, history=history)\
\
if __name__ == '__main__':\
    app.run(debug=True)\
}