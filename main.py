class Mashina:
    def __init__(self, model, narx, holat):
        self.model = model
        self.narx = narx
        self.holat = holat

class CarRentalSystem:
    def __init__(self):
        self.mashinalar = []

    def qo'sh_mashina(self, model, narx, holat):
        mashina = Mashina(model, narx, holat)
        self.mashinalar.append(mashina)

    def ko'rsat_mashinalar(self):
        for mashina in self.mashinalar:
            print(f"Mashina modeli: {mashina.model}, Kunlik narxi: {mashina.narx}, Holati: {mashina.holat}")

    def ijaraga_ber(self, model):
        for mashina in self.mashinalar:
            if mashina.model == model and mashina.holat == "Tayyor":
                mashina.holat = "Ijara qilingan"
                print(f"Mashina {model} ijaraga berildi.")
                return
        print(f"Mashina {model} mavjud emas yoki ijaraga berilmagan.")

    def qaytarish(self, model):
        for mashina in self.mashinalar:
            if mashina.model == model and mashina.holat == "Ijara qilingan":
                mashina.holat = "Tayyor"
                print(f"Mashina {model} qaytarildi.")
                return
        print(f"Mashina {model} mavjud emas yoki qaytarilmagan.")

# Misol
car_rental = CarRentalSystem()
car_rental.qo'sh_mashina("Toyota", 500, "Tayyor")
car_rental.qo'sh_mashina("Honda", 600, "Tayyor")
car_rental.ko'rsat_mashinalar()
car_rental.ijaraga_ber("Toyota")
car_rental.ko'rsat_mashinalar()
car_rental.qaytarish("Toyota")
car_rental.ko'rsat_mashinalar()
```

Bu kodda biz mashinalar haqida ma'lumot saqlash uchun `Mashina` klassi yaratdik. Keyin `CarRentalSystem` klassida mashinalarni qo'shish, ko'rsatish, ijaraga berish va qaytarish uchun metodlar yaratdik. Misol uchun mashinalarni qo'shish, ko'rsatish, ijaraga berish va qaytarish uchun metodlar ishlatdik.
