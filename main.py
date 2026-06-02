import csv
class equipe:
    def __init__(self,nom,points,dg,bm,bc):
        self.nom=nom.strip().lower()
        self.points=int(points)
        self.dg=int(dg)
        self.bm=int(bm)
        self.bc=int(bc)
        
    def __repr__(self):
        return f"{self.nom} {self.points}points {self.bm}buts marqués {self.bc}buts concédés |difference de buts: {self.dg}"    

class championnat:
    def __init__(self):
        self.equipe=[]
        self.nb_match=0
    def charger_equipe(self,fichier):
        with open (fichier,"r",newline="") as file:
            print("**********chargement des equipes*********")
            reader=csv.DictReader(file)
            for team in reader:
                print(team)
                self.equipe.append(equipe(team["nom"],team["points"], team["dg"],team["bm"],team["bc"]))    
    def match(self,nom1,g1: int,g2: int,nom2):
        self.nb_match+=1

        eq1=next((team for team in self.equipe if team.nom==nom1.strip().lower()),None)
        eq2=next((team for team in self.equipe if team.nom==nom2.strip().lower()),None)  
        if eq1 is None or eq2 is None:
            print("une des equipes n'existe pas")
            return
        
        eq1.bm+=g1
        eq1.bc+=g2
        eq2.bm+=g2
        eq2.bc+=g1

        if g1>g2:
            gd=g1-g2
            eq1.points+=3
            eq1.dg+=gd
            eq2.dg-=gd
        elif g1<g2:
            gd=g2-g1
            eq2.points+=3
            eq2.dg+=gd  
            eq1.dg-=gd
        else:
            eq1.points+=1
            eq2.points+=1        
            
    def actualiser(self,fichier):
        with open(fichier,"w")as file:
            champs=["nom","points","dg","bm","bc"]
            writer=csv.DictWriter(file,champs)
            writer.writeheader()
            for team in self.equipe:
                writer.writerow({"nom":team.nom,"points":team.points,"dg":team.dg,"bm":team.bm,"bc":team.bc})
    def classement(self):
        self.equipe.sort(key=lambda team:(team.points,team.dg),reverse=True)  

    def statistiques(self):
        print(f"===STATISTIQUES JOURNEE {self.nb_match}===")
        
        buts=0
        for team in self.equipe:
            buts += team.bm
        print(f"Total de but marqués: {buts}")    
        print(f"Moyenne de buts par match: {buts/self.nb_match:.2f}")
        best_attack=max(self.equipe,key=lambda team:team.bm)
        best_defense=min(self.equipe,key=lambda team:team.bc)
        print(f"Equipe la plus prolifique en attaque {best_attack.nom} ({best_attack.bm} buts) marqués")
        print(f"Equipe la plus prolifique en defense {best_defense.nom} ({best_defense.bc} buts) concédés")


    def the_best(self):
        print(f"THE CHAMPIONS ARE : {self.equipe[0].nom}")
    def show_classement(self):
        for i, team in enumerate(self.equipe,start=1):
            print(f"{i}- {team.nom} / {team.points} / {team.dg}\n")
    
           
c=championnat()           
c.charger_equipe("equipe.csv")
print([team.nom for team in c.equipe])
print("**********journee-1*********")
c.match("om",1,4,"psg")
c.match("lens",1,1,"ol")
c.classement()
print("N- /team/points/DG")
c.show_classement()
print("**********journee-2*********")
c.match("lens",3,1,"om")
c.match("ol",0,4,"psg")
c.classement()
print("N- /team/points/DG")
c.show_classement()
print("**********journee-3*********")
c.match("ol",3,4,"om")
c.match("lens",1,5,"psg")
c.classement()
print("N- /team/points/DG")
c.show_classement()
c.statistiques()
c.the_best()
c.actualiser("equipe.csv")