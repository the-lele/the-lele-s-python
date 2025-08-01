
class Estudante:
    def __init__(self,matricula,vai_lanchar,data_lanche):
        self.matricula = matricula
        self.vai_lanchar = vai_lanchar
        self.data_lanche = data_lanche 
        
    def lanche(self):
        if self.vai_lanchar == True:
            print(self.matricula,"vai lanchar",self.data_lanche)
        else:
            print(self.matricula,"não vai lanchar",self.data_lanche)
            
estudante = Estudante(2284570,True,'01/08/2025')
estudante.lanche()