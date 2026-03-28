#******* USAR DATETIME

#CRIAR FUNÇÕES PARA REGISTRO
#USAR DEF, FOR, WHILE, IF, ELIF, ELSE
#- EQUIPE: TESTADOR, CRIADOR DO BANCO FICTICIO DE TESTE, IMPLEMENTAÇÃO (O RESTANTE, CADA UM FAZENDO UM PEDAÇO DA FUNÇÃO)

#Data e Horário de saída das peças 
#Acesso individualizado ao estoque por funcionário
#Acessos restritos
#Cadastrar o código da peça
#Mostrar o estoque procurando por código, nome do produto
#Data de entrada da peça
#Atualização do valor pela data atual
#Classificar a peça pelo tamanho
#estoque saída com a equipe de vendas
#O código ter uma característica do produto. Exemplo PNEU PN001X (X todos os carros compatíveis)
#Peça e compatibilidade País
#Acessos em nuvem (próximo módulo- ETAPA 2)

import pandas as pd
from bd import Bd_json
db = Bd_json("/database/bd_pecas.json")

df = pd.read_json('bdpy.json')
        
class Peca:
    def __init__(self, id, peca, tipo, compatibilidade, fabricante, data_fabricacao):
        self.id = id                                    
        self.peca = peca
        self.tipo = tipo
        self.compatibilidade = compatibilidade
        self.fabricante = fabricante
        self.data_fabricacao = data_fabricacao

        db.appendItem(self.id, self.peca, self.tipo, self.compatibilidade, self.fabricante, self.data_fabricacao)
