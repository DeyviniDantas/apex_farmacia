# database/conexao.py
import  mysql.connector
from mysql.connector import Error

class BancoDados:
    def __init__(self):
        # Configuracao de acesso ao Docker
        self.config = {
            'host': 'localhost',
            'user': 'root',
            'password': 'ddfl1978',
            'database': 'apex_farmacia_db'
        }

    def conectar(self):
        # Retorna o objeto de conexao pura
        try:
            conexao = mysql.connector.connect(**self.config)
            return conexao
        except Error as e:
            print(f"❌ Erro ao conectar: {e}")
            return None
        
# --- EXEMPLO DE USO COM A CLAUSULA WITH ---

def testar_sistema():
    db = BancoDados()

    # Aqui esta o 'with' gerenciando a conexao
    # Uso do 'closing' para garantir que o fechamento aconteca
    from contextlib import closing

    try:
        with closing(db.conectar()) as conexao:
            if conexao and conexao.is_connected():
                print("🏁 Conexao aberta com 'with'!")
                cursor = conexao.cursor()
                cursor.execute("SELECT DATABASE();")
                linha = cursor.fetchone()
                print(f"Banco ativo: {linha}")

        # Assim que sai do bloco acima, o 'with' FECHA a conexao sozinho.
        print("🔌 Conexao fechada automaticamente pelo 'with'.")
    except Exception as error:
        print(f"Erro no processo: {error}")