from flask import Flask, render_template
import json

app = Flask(__name__)

# 1. Rota Home (Página Inicial)
@app.route('/')
def home():
    return render_template('index.html')

# 2. Rota Casas (Catálogo)
@app.route('/casas')
def casas():
    # Carregamos o JSON apenas quando o usuário entra na página de casas
    with open('casas.json', 'r', encoding='utf-8') as f:
        lista_casas = json.load(f)
    return render_template('casas.html', casas=lista_casas)

# 3. Rota Sobre Nós
@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

# 4. Rota Contato
@app.route('/contato')
def contato():
    return render_template('contato.html')

if __name__ == '__main__':
    app.run(debug=True)