import os
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from models import db, Tarefa


basedir = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'instance', 'tarefas.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)


with app.app_context():
    db.create_all()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        descricao = request.form['descricao']
        if descricao:
            nova_tarefa = Tarefa(descricao=descricao)
            db.session.add(nova_tarefa)
            db.session.commit()
        return redirect(url_for('index'))

    tarefas = Tarefa.query.all()
    return render_template('index.html', tarefas=tarefas)

@app.route('/excluir/<int:tarefa_id>')
def excluir(tarefa_id):
    tarefa = Tarefa.query.get_or_404(tarefa_id)
    db.session.delete(tarefa)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/editar/<int:tarefa_id>', methods=['GET', 'POST'])
def editar(tarefa_id):
    tarefa = Tarefa.query.get_or_404(tarefa_id)

    if request.method == 'POST':
        nova_descricao = request.form['descricao']
        if nova_descricao:
            tarefa.descricao = nova_descricao
            db.session.commit()
            return redirect(url_for('index'))

    return render_template('editar.html', tarefa=tarefa)

if __name__ == '__main__':
    app.run(debug=True)
