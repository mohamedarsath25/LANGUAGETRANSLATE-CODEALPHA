from flask import Flask, render_template, request
from googletrans import Translator

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    translated_text = ""

    if request.method == 'POST':
        text = request.form['text']
        source = request.form['source']
        target = request.form['target']

        translator = Translator()
        result = translator.translate(
            text,
            src=source,
            dest=target
        )

        translated_text = result.text

    return render_template(
        'index.html',
        translated_text=translated_text
    )

if __name__ == '__main__':
    app.run(debug=True)
