from flask import Flask, render_template, request
from datetime import date
import random
import string

app = Flask(__name__)

datetoday = date.today().strftime("%m_%d_%y")
datetoday2 = date.today().strftime("%d-%B-%Y")

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/genpassword', methods=['GET','POST'])
def genpassword():
    minpasslen = 8
    maxpasslen = 20
    
    passlen = int(request.form.get('passlen'))

    if passlen<minpasslen:
        return render_template('index.html',datetoday2=datetoday2,mess=f'Atleast create a {minpasslen} digit password...')

    if passlen>maxpasslen:
        return render_template('index.html',datetoday2=datetoday2,mess=f'Can Create a max {maxpasslen} digit password...')
    
    include_spaces = request.form.get('includeSpaces')
    include_numbers = request.form.get('includeNumbers')
    include_symbols = request.form.get('includeSymbols')
    include_uppercase_letters = request.form.get('includeUppercaseletters')

    lowercase_letters = string.ascii_lowercase
    uppercase_letters = string.ascii_uppercase
    digits = string.digits
    special_chars = string.punctuation
    
    char_sets = [lowercase_letters]

    # Add character sets based on the parameters
    if include_spaces == 'on':
        char_sets.append(' ')
    if include_numbers == 'on':
        char_sets.append(digits)
    if include_symbols == 'on':
        char_sets.append(special_chars)
    if include_uppercase_letters == 'on':
        char_sets.append(uppercase_letters)

    all_chars = ''.join(char_sets)
    password = ''.join(random.choices(all_chars, k=passlen))

    return render_template('index.html', datetoday2=datetoday2, generatedpassword=password)

if __name__ == '__main__':
    app.run(debug=True)
