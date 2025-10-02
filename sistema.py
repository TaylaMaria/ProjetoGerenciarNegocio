import mysql.connector
from relatorio import Relatorio

class Main:

    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="tay123456",
            database="acougue"
        )
        self.cursor = self.conn.cursor(dictionary=True)
        self.relatorio = Relatorio(self.cursor, self.conn)

    def menu_principal(self):
        while True:
            print("\nMENU PRINCIPAL")
            print("1 - Venda à vista")
            print("2 - Venda a praso")
            print("3 - Investimento")
            print("4 - Relatório")
            print("0 - Sair")

            opc = input("Escolha: ")

            if opc == '0':
                self.fechar_conexao()
                print("Saindo do sistema...")
                break
            elif opc == '1':
                self.venda()
            elif opc == '2':
                self.menu_venda_fiado()
            elif opc == '3':
                self.investimento()
            elif opc == '4':
                self.menu_relatorio()
            else:
                print("Opção inválida! Tente novamente.")


    def venda(self):
        descricao = input("Descrição: ")
        valor = float(input("Valor: "))

        self.cursor.execute("""
            INSERT INTO venda(descricao, valor) 
            VALUES (%s, %s)
        """, (descricao, valor))
        self.conn.commit()
        print("Venda registrada com sucesso!")


    def investimento(self):
        descricao = input("Descrição: ")
        valor = float(input("Valor: "))

        self.cursor.execute("""
            INSERT INTO investimento(descricao, valor) 
            VALUES (%s, %s)
        """, (descricao, valor))
        self.conn.commit()
        print("Investimento registrado com sucesso!")


    def menu_venda_fiado(self):
        while True:
            print("\nMENU VENDA A PRASO")
            print("1 - Registrar venda a praso")
            print("2 - Dar baixa em venda a praso")
            print("0 - Voltar")

            opc = input("Escolha: ")

            if opc == '0':
                break
            elif opc == '1':
                self.registrar_fiado()
            elif opc == '2':
                self.dar_baixa_fiado()
                
            else:
                print("Opção inválida! Tente novamente.")


    def registrar_fiado(self):
        nome = input("Nome do cliente: ")
        descricao = input("Descrição: ")
        valor = float(input("Valor: "))

        self.cursor.execute("""
            INSERT INTO fiado(descricao, nome, valor)
            VALUES (%s, %s, %s)
        """, (descricao, nome, valor))
        self.conn.commit()
        print("Venda a praso registrada com sucesso!")


    def dar_baixa_fiado(self):
        self.cursor.execute("SELECT * FROM fiado")
        registros = self.cursor.fetchall()

        if not registros:
            print("Não há vendas fiado registradas.")
            return

        print("\nVendas Fiado:")
        for r in registros:
            print(f"ID: {r['id']} | Cliente: {r['nome']} | Valor: R${r['valor']} | Descrição: {r['descricao']}")

        try:
            id_baixa = int(input("\nDigite o ID para dar baixa: "))
            valor_pago = float(input("Valor pago: "))
        except ValueError:
            print("Entrada inválida! Digite apenas números.")
            return

        
        self.cursor.execute("SELECT * FROM fiado WHERE id = %s", (id_baixa,))
        registro = self.cursor.fetchone()

        if not registro:
            print("ID não encontrado!")
            return

        valor_total = float(registro['valor'])
        descricao = registro['descricao']

        if valor_pago >= valor_total:
            
            self.cursor.execute("DELETE FROM fiado WHERE id = %s", (id_baixa,))
            self.conn.commit()

            self.cursor.execute("""
                INSERT INTO venda (descricao, valor) 
                VALUES (%s, %s)
            """, (descricao, valor_total))
            self.conn.commit()
            print("Pagamento totalmente quitado e registrado como venda!")

        else:
            self.cursor.execute("""
                UPDATE fiado SET valor = valor - %s WHERE id = %s
            """, (valor_pago, id_baixa))
            self.conn.commit()

            self.cursor.execute("""
                INSERT INTO venda (descricao, valor) 
                VALUES (%s, %s)
            """, (descricao, valor_pago))
            self.conn.commit()
            print("Pagamento parcial registrado. Valor restante atualizado no sistema.")

    def menu_relatorio(self):
        while True:
            print("\nMENU RELATÓRIO")
            print("1 - Resumo financeiro do mês")
            print("2 - Vendas do mes")
            print("3 - Compras a praso do mes")
            print("0 - Voltar")

            opc = input("Escolha: ")

            if opc == '0':
                break
            elif opc == '1':
                self.relatorio.resumo_mes()
            elif opc == '2':
                self.relatorio.vendas_mes()
            elif opc == '3':
                self.relatorio.fiado_mes()
            else:
                print("Opção inválida! Tente novamente.")

        
    def fechar_conexao(self):
        self.cursor.close()
        self.conn.close()

if __name__ == "__main__":
    app = Main()
    app.menu_principal()
