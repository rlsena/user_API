from flask import Flask, request, jsonify
from flasgger import Swagger

app = Flask(__name__)
swagger = Swagger(app)

# Dados simulados
usuarios = [
    {"id": 1, "nome": "Alice"},
    {"id": 2, "nome": "Bob"},
]

@app.route('/')
def home():
    return "API Simples com Swagger para Testes de Segurança"

@app.route('/usuarios', methods=['GET'])
def listar_usuarios():
    """
    Lista todos os usuários
    ---
    responses:
      200:
        description: Lista de usuários
        examples:
          application/json: [{"id": 1, "nome": "Alice"}]
    """
    return jsonify(usuarios)

@app.route('/usuario/<int:id>', methods=['GET'])
def obter_usuario(id):
    """
    Obtém um usuário pelo ID
    ---
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID do usuário
    responses:
      200:
        description: Usuário encontrado
      404:
        description: Usuário não encontrado
    """
    usuario = next((u for u in usuarios if u["id"] == id), None)
    if usuario:
        return jsonify(usuario)
    return jsonify({"erro": "Usuário não encontrado"}), 404

@app.route('/usuario', methods=['POST'])
def criar_usuario():
    """
    Cria um novo usuário
    ---
    parameters:
      - name: body
        in: body
        required: true
        schema:
          id: Usuario
          required:
            - nome
          properties:
            nome:
              type: string
    responses:
      201:
        description: Usuário criado com sucesso
      400:
        description: Erro nos dados de entrada
    """
    dados = request.get_json()
    if not dados or 'nome' not in dados:
        return jsonify({"erro": "Nome é obrigatório"}), 400

    novo_id = max(u["id"] for u in usuarios) + 1
    novo_usuario = {"id": novo_id, "nome": dados["nome"]}
    usuarios.append(novo_usuario)
    return jsonify(novo_usuario), 201

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
