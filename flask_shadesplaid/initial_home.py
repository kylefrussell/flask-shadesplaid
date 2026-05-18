from flask import Flask, render_template, redirect

app = Flask(__name__)

link_text = '<a href="https://cisco-my.sharepoint.com/:w:/r/personal/kyrussel_cisco_com/_layouts/15/Doc.aspx?sourcedoc=%7BA2DBE883-6C2C-42D0-99FC-01FCC206B40B%7D&file=Running%20Document%20of%20Notes.docx&action=default&mobileredirect=true">Click this link</a>'

@app.route('/')
def index():
    return render_template('index.html', content='Testing')

@app.route('/home')
def home():
    return render_template('index.html', content='Testing')

@app.route('/events')
def events():
    return render_template('events.html', content='Testing')

@app.route('/events/kakondobie_livestream')
def events_kakondobie_livestream():
    # return redirect('https://www.youtube.com/channel/UCMjCxUdIr4BUKIiDwqKy6JA')
    return render_template('kakondobie_livestream.html', content='Testing')

if __name__ == "__main__":
    app.run(debug=True)

