from flask import Flask, render_template, request, redirect, url_for
import language_tool_python
from spellchecker import SpellChecker
from textblob import TextBlob

app = Flask(__name__)
tool = language_tool_python.LanguageToolPublicAPI('en-US')
spell = SpellChecker()
history = []

def correct_spelling(text):
    words = text.split()
    corrected = []
    for word in words:
        if spell.unknown([word]):
            corrected_word = spell.correction(word)
            corrected.append(corrected_word if corrected_word else word)  # use original word if None
        else:
            corrected.append(word)
    return " ".join(corrected)


def correct_grammar(text):
    matches = tool.check(text)
    return language_tool_python.utils.correct(text, matches)

@app.route("/", methods=["GET", "POST"])
def index():
    global history
    corrected_text = ""
    original_text = ""
    if request.method == "POST":
        original_text = request.form["input_text"]
        spelling_corrected = correct_spelling(original_text)
        corrected_text = correct_grammar(spelling_corrected)
        history.insert(0, {"input": original_text, "output": corrected_text})

    return render_template("index.html", corrected_text=corrected_text, history=history)

@app.route("/clear", methods=["POST"])
def clear_history():
    global history
    history = []
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)
