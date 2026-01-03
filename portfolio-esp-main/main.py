from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    show_python = False
    show_discord = False
    show_html = False
    show_db = False

    if request.method == 'POST':
        if request.form.get('button_python'):
            show_python = True

        if request.form.get('button_discord'):
            show_discord = True

        if request.form.get('button_html'):
            show_html = True
        
        if request.form.get('button_db'):
            show_db = True

    return render_template(
        'index.html',
        show_python=show_python,
        show_discord=show_discord,
        show_html=show_html,
        show_db=show_db 
    )

if __name__ == "__main__":
    app.run(debug=True)
