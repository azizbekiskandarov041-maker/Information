# class student: 
#     """Talaba nomli klass yaratamiz""" 
#     def __init__(self,ism,familiya,email): 
#         """Talabaning xususiyatlari""" 
#         self.ism = ism 
#         self.familiya = familiya 
#         self.email= email 
     
#     def get_name(self): 
#         """Talabaning ismini qaytaradi""" 
#         return self.ism 
     
#     def get_lastname(self): 
#         """Talabaning familiyasini qaytaradi""" 
#         return self.familiya 
     
#     def get_fullname(self): 
#         """Talabaning ism-familiyasini qaytaradi""" 
#         return f"{self.ism} {self.familiya}" 
     
#     def get_mail(self,mail): 
#         """Talabaning yoshini qaytaradi""" 
#         return mail-self.email 
     
#     def tanishtir(self): 
#         print(f"Ismim {self.ism} {self.familiya}. {self.email} yilda tu'gilganman") 
# student('Azizbek','Iskandarov','azizbek2112@gmail.com')

# 1,2,3-misollar









# yana bitta


class User:
    def __init__(self,ism,familya,email,yosh):
        self.ism=ism
        self.familya=familya
        self.email=email
        self.yosh=yosh
        print(f'Men {self.ism} {self.familya},emaylim {self.email},{self.yosh} yoshdaman')
User('Azizbek','Iskandarov','x',13)

