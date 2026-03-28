import pandas as pd
import json

class Bd_json:
    def __init__(self, db_name : str):
        self.db_name = db_name 
        
    def __connOpenJson(self):
        try:
            file_name = self.db_name
            if not file_name.endswith(".json"):
                file_name += ".json"
            else:
                pass
            with open(file_name, 'r', encoding='utf-8') as read:
                dados = json.load(read)
                
                dados['pecas'] = [
                {
                    k.lower(): v.lower() if isinstance(v, str) else v
                    for k, v in item.items() 
                }
                for item in dados['pecas']
            ]
            df = pd.DataFrame(dados['pecas'], columns = ["id","peca", "tipo", "parte", "veiculos","fabricante", "data_fabricacao"])
            return df
        except FileNotFoundError:
            print("a pasta não existe")
            return None
        
    def pesquisa(self, **kwargs):
        df = self.__connOpenJson()
        df.columns = df.columns.str.lower()
        filtro = df.copy()
        for  coluna, valor in kwargs.items():
            coluna = coluna.lower()
            valor = valor.lower()

            if coluna not in filtro.columns:
                print(f"coluna invalida {coluna }")
                return None
            filtro = filtro[filtro[coluna].astype(str).str.contains(valor, case=False, na = False)]
        return filtro
    
    def appendItem(self, id_peca, nome_peca, tipo_peca, veiculos, fabricante, data_fabricacao):
        df = self.__connOpenJson()

        data_convertida = pd.to_datetime(data_fabricacao, format='%Y-%m-%d', errors="coerce")

        if pd.isna(data_convertida):
            raise ValueError("Data de fabricação deve estar no formato YYYY-MM-DD")

        novos_dados = pd.DataFrame([{
            "id": id_peca,
            "peca": nome_peca,
            "tipo": tipo_peca,
            "veiculos": veiculos,
            "fabricante": fabricante,
            "data_fabricacao": data_fabricacao
        }])

        df_atualizado = pd.concat([df, novos_dados], ignore_index=True)

        with open(self.db_name, 'w', encoding='utf-8') as f:
            json.dump({"pecas": df_atualizado.to_dict(orient="records")}, f, indent=4, ensure_ascii=False)

    
    def verBanco(self):
        df = self.df
        print(df)
