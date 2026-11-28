
from flask import Flask, jsonify, render_template

app = Flask(__name__)

wordList = open('dict.txt').read().splitlines()


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/getwords/<path:guesses>')
def get_words(guesses):
    if "/" in guesses:
        indivual_guesses = guesses.split("/")
    else:
        indivual_guesses = [guesses[i:i+10] for i in range(0, len(guesses), 10)]
    print(indivual_guesses)
    pList = [word for word in wordList if len(word) == 5]

    for guess in indivual_guesses:
        word_guess = guess[0:5]
        colors = guess[5:10]
        word_guess = word_guess.lower()

        # 0 = gray, 1 = yellow, 2 = green
        for idx, c in enumerate(colors):
            if c == "0":
                dupe = False
                for idx2, ch in enumerate(word_guess):
                    if ch == word_guess[idx] and colors[idx2] != "0":
                        dupe = True
                if not dupe:        
                    pList = [word for word in pList if word_guess[idx] not in word]

            elif c == "1":
                pList = [word for word in pList if word[idx] != word_guess[idx] and word_guess[idx] in word]

            elif c == "2":
                pList = [word for word in pList if word[idx] == word_guess[idx]]

    return jsonify(pList)

if __name__ == '__main__':
    app.run(debug=True)
