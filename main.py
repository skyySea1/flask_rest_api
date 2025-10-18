from flask import Flask, request, jsonify
from flask_restful import Resource, Api
from sqlalchemy import create_engine
from json import dumps

db_connect = create_engine('sqlite:///exemplo.db')
app = Flask(__name__)

# Api é a classe principal do Flask-RESTful que permite criar uma REST API
# Ela envolve a aplicação Flask e fornece métodos para adicionar recursos (endpoints)
# O objeto api criado aqui será usado para registrar as classes Resource como endpoints da API
api = Api(app)


class Users(Resource):
    def get(self):
        conn = db_connect.connect()
        query = conn.execute("select * from user")
        result = [dict(zip(tuple(query.keys()), i)) for i in query.cursor]
        return jsonify(result)

    def post(self):
        conn = db_connect.connect()
        name = request.json['name']
        email = request.json['email']

        conn.execute(
            "insert into user values(null, '{0}','{1}')".format(name, email))

        query = conn.execute('select * from user order by id desc limit 1')
        result = [dict(zip(tuple(query.keys()), i)) for i in query.cursor]
        return jsonify(result)

    def put(self):
        conn = db_connect.connect()
        id = request.json['id']
        name = request.json['name']
        email = request.json['email']

        conn.execute("update user set name ='" + str(name) +
                     "', email ='" + str(email) + "'  where id =%d " % int(id))

        query = conn.execute("select * from user where id=%d " % int(id))
        result = [dict(zip(tuple(query.keys()), i)) for i in query.cursor]
        return jsonify(result)

class UserById(Resource):
    def delete(self, id):
        conn = db_connect.connect()
        conn.execute("delete from user where id=%d " % int(id))
        return {"status": "success"}

    def get(self, id):
        conn = db_connect.connect()
        query = conn.execute("select * from user where id =%d " % int(id))
        result = [dict(zip(tuple(query.keys()), i)) for i in query.cursor]
        return jsonify(result)

# api.add_resource() é o método que registra uma classe Resource como um endpoint da API
# Parâmetros:
#   1. A classe Resource (como Users ou UserById) que define os métodos HTTP (get, post, put, delete)
#   2. A rota/URL onde o recurso estará disponível (ex: '/users')
#   3. (Opcional) Parâmetros de rota podem ser especificados com <nome> (ex: '/users/<id>')
# 
# Quando uma requisição HTTP é feita para a rota, o Flask-RESTful automaticamente
# chama o método correspondente na classe Resource (GET -> get(), POST -> post(), etc.)
api.add_resource(Users, '/users') 
# Este recurso usa parâmetro de rota <id> que é passado como argumento para os métodos da classe
api.add_resource(UserById, '/users/<id>') 

if __name__ == '__main__':
    app.run()