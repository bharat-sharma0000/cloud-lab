from flask import Flask

app=Flask(_name_)

@app.route('/')
def home():
  return "hello,my Api is running"

@app.route('/api')
def api():
  return{"MESSAGE":THIS IS MY FIRST API")

if_name_=='_main_':
  app.run()
