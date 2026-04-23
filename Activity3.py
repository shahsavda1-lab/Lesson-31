class Japan:
    def capital(self):
        print('Tokyo is capital of Japan.')

    def language(self):
        print('Japanese is the most widely spoken language of Japan')

    def type(self):
        print('Japan is a developing country')

class USA:
    def capital(self):
        print('Washington,D.C. is capital of USA.')

    def language(self):
        print('English is the primary language of USA')

    def type(self):
        print('Usa is a developed country')

obj_Japan=Japan()
obj_USA=USA()

for country in(obj_Japan,obj_USA):
    country.capital()
    country.language()
    country.type()
    