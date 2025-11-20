print("pomoc (s tanky - bům bům :3)")

# co vypsat (hlavní) - typ tanku, počet osádky, kalibr kanónu, hmotnost, max. rychlost
# Tenhle kód, velmi překvapivě, nefunguje :,)

class Default:
    def __init__(self, Typ_tanku: str, Pocet_osadky: int, Kalibr_kanonu: float, Narodnost: str, Kusu_vyrobeno: int):
        self.Typ_tanku = str(Typ_tanku)
        self.Pocet_osadky = int(Pocet_osadky)
        self.Kalibr_kanonu = float(Kalibr_kanonu)
        self.Narodnost = str(Narodnost)
        self.Kusu_vyrobeno = int(Kusu_vyrobeno)

    def Průbojnost_kanónu(self):
        if self.Kalibr_kanonu <= 20:
            return f"Kanón není zcela nejlepší"
        
        elif self.Kalibr_kanonu <= 60:
            return f"Kanón je na bojišti docela efektivní"
        
        else:
            return f"Kanón je opravdu skvělý!"

    def jed(self):
        print("Výjezd z továrny!")



class Lehký_tank(Default):
    def __init__(self, Typ_tanku: str, Pocet_osadky: int, Kalibr_kanonu: float, Narodnost: str, Kusu_vyrobeno: int, Hmotnost: float, Vykon: float):
        super().__init__(Typ_tanku, Pocet_osadky, Kalibr_kanonu, Narodnost, Kusu_vyrobeno)
        self.Hmotnost = float(Hmotnost)
        self.Výkon = float(Vykon)

    def výkon_na_hmotnost(self):
        return f"Výkon tanku je {self.Vykon/self.Hmotnost}"
    
    def jed(self):
        print("Výjezd na podporu!")

        

class Těžký_tank(Default):
    def __init__(self, Typ_tanku: str, Pocet_osadky: int, Kalibr_kanonu: float, Narodnost: str, Kusu_vyrobeno: int, Pancir_mm: float):
        super().__init__(Typ_tanku, Pocet_osadky, Kalibr_kanonu, Narodnost, Kusu_vyrobeno)
        self.Pancir_mm = float(Pancir_mm)


    def Odolnost_pancire(self):
        return f"Tank má odolnost pancíře {self.Pancir_mm}mm"
    
    def jed(self):
        print("Výjezd na přední frontu!")
    

print(super)

Lt = Lehký_tank("Lehký", 4, 37, "Československo", 1400, 9, 150)
Tiger = Těžký_tank("Těžký", 5, 100, "Německo", 400, 120)
print(Lt.Kalibr_kanonu)

for x in (Tiger, Lt):
    x.jed()