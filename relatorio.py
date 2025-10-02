from datetime import datetime

class Relatorio:
    def __init__(self, cursor, conn):
        self.cursor = cursor
        self.conn = conn


    def resumo_mes(self, mes=None, ano=None):
        if mes is None:
            mes = datetime.now().month
        if ano is None:
            ano = datetime.now().year

        query = """
        SELECT SUM(valor) AS total_vendas
        FROM venda
        WHERE MONTH(data) = %s AND YEAR(data) = %s
        """
        self.cursor.execute(query, (mes, ano))
        resultado = self.cursor.fetchone()

        total_vendas = resultado['total_vendas'] or 0

        query = """
        SELECT SUM(valor) AS total_gastos
        FROM investimento
        WHERE MONTH(data) = %s AND YEAR(data) = %s
        """
        self.cursor.execute(query, (mes, ano))
        resultado = self.cursor.fetchone()

        total_gastos = resultado['total_gastos'] or 0
        lucro = total_vendas - total_gastos

        print("\nRESUMO FINANCEIRO ")
        print(f"Total Vendas:   R$ {total_vendas:.2f}")
        print(f"Total Gastos:   R$ {total_gastos:.2f}")
        print(f"Lucro Líquido:  R$ {lucro:.2f}")

    def vendas_mes(self, mes=None, ano=None):
        if mes is None:
            mes = datetime.now().month
        if ano is None:
            ano = datetime.now().year

        query = """
        SELECT v.id, v.descricao, v.valor, DATE_FORMAT(data, '%d/%m/%Y %H:%i') AS data_venda
        FROM venda AS v
        WHERE MONTH(data) = %s AND YEAR(data) = %s
        """
        self.cursor.execute(query, (mes, ano))
        resultado = self.cursor.fetchall()

        if not resultado:
            print("Nenhuma venda nesse mes!")

        print("\nRELATÓRIO DE VENDAS")
        cabecalho = f"{'ID'.ljust(5)}{'Descrição'.ljust(15)}{'Valor'.ljust(12)}"
        print(cabecalho)
        print("-" * len(cabecalho))

        for v in resultado:
            print(f"{v['id']:<5}{v['descricao']:<20}R$ {v['valor']:<10.2f}{v['data_venda']}")
        
        print("-" * len(cabecalho))



    def fiado_mes(self, mes=None, ano=None):
        if mes is None:
            mes = datetime.now().month
        if ano is None:
            ano = datetime.now().year

        query = """
        SELECT v.id, v.descricao, v.valor, v.nome, DATE_FORMAT(data, '%d/%m/%Y %H:%i') AS data_venda
        FROM fiado AS v
        WHERE MONTH(data) = %s AND YEAR(data) = %s
        """
        self.cursor.execute(query, (mes, ano))
        resultado = self.cursor.fetchall()

        if not resultado:
            print("Nenhuma compra a prazo nesse mes!")

        print("\nRELATÓRIO DE VENDAS A PRASO")
        cabecalho = f"{'ID':<5}{'Nome':<20}{'Descrição':<25}{'Valor (R$)':<15}{'Data'}"
        print(cabecalho)
        print("-" * len(cabecalho))

        for v in resultado:
            print(f"{v['id']:<5}{v['nome']:<20}{v['descricao']:<25}R$ {v['valor']:<10.2f}{v['data_venda']}")
        
        print("-" * len(cabecalho))
        
        