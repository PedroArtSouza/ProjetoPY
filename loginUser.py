class User:
    #instanciando propriedades do objeto
    #o __init___ é o metodo usado para instanciar obhetos
    def __init__(self, nome : str, nivel : int, ):
        self.nome = nome
        #o __ faz o python reconhecer como um atributo privado que nao pode ser alterado
        # por qualquer um em quialquer isntancia
        self.nivel = nivel


    #faz com que ao chamar algum objeto nao tenha q chamar uma função
    #simplificando a sintaxe apenas para User.nome ao inves de User.nome()
    @property
    def nome(self):
        return self._nome


    @property
    def nivel(self):
        return self.__nivel
       
    #um setter faz com que possa ser atribuido o valor nome a um onjeto mesmo estando privado


    # setter do nome
    @nome.setter
    def nome(self, nome):
        self._nome = nome


    # setter do nivel
    @nivel.setter
    def nivel(self, nivel):
        if nivel not in(0,1):
            raise ValueError("Nivel deve ser 0 (comum) ou 1 (admin)")
        else:
            self.__nivel = nivel
       
    #o __Repr__ faz com que ao printar um objeto seja exibidas todas as informações dele
    def __repr__(self):
        return(f"usuario: {self.nome}, nivel: {self.nivel}")
   
    #retorna true se o nivel for igual a 1(usuario é admin)
    #retorna false se o nivel for igual a 0(usuario comum)
    def is_admin(self):
        return self.nivel == 1




def verify_special_caracter(texto):
    caracteres_especiais = (
        "!", "@", "#", "$", "%", "&", "*", "(", ")", "-", "_",
        "+", "=", "{", "}", "[", "]", ":", ";", "<", ">", "?",
        "/", "|", "\\"
    )
    while not any(c in texto for c in caracteres_especiais):
        print("senha invalida, você deve digitar ao menos um caracter especial")
        texto = input("digite a senha novamente")


    return True    

#TODO
# def login():
#     nome = input("digite seu nome: ")
#     senha = input("digite sua senha")
#     if nome in bd
#         if senha in nome
           
def registro():
    nome = input("digite seu nome: ")
    senha = input("digite sua senha")
    while not isinstance(nome, str):
        print("digite um nome valido")
        input()
   
    while verify_special_caracter(nome) == True:
        print("seu nome não pode conter nenhum caracter especial")
        nome = input("digite novamente: ")
   
   
    if senha == nome:
        print("senha fraca")
        while senha == nome:
            nome = input(f"digite uma senha que contenha um caracter especial presente na lista: {verify_special_caracter()}")
    if verify_special_caracter(senha) == True:
        print("usuario cadastrado com sucesso")
           
    senha = input("digite sua senha: ")
    print("ou entao digite 1 para se cadastrar")
    input()    

def menu(user : object):
    if user.is_admin() == 1:
        print(f"{"*" * 10} MENU_ADMIN{"*" * 10}")
        print("OPCOES:")
        print("MENU PRINCIPAL = 1")
        print("CADASTRAR USUARIO = 2")
        print("ALTERAR CADASTRO = 3")
        print("Fechar menu = 0")

jorge = User("jorge", 1)

print(jorge.nome)
print(jorge.is_admin())








           











