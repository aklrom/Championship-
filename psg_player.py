
import csv
# class player:
#     def __init__(self,nom,number,goals,assists):
#         self.nom=nom.strip().lower()
#         self.number=int(number)
#         self.goals=int(goals)
#         self.assists=int(assists)

#     def __repr__(self):
#         return f"{self.nom} {self.number} {self.goals} {self.assists}"



# class psg_team:
#     def __init__(self):
#         self.players=[]
#         self.nb_match=0

#     def charger_team(self,fichier):
#         with open(fichier,'r',newline="") as file:
#             print(".........chargement des joueurs...........")
#             reader=csv.DictReader(file)
#             for joueur in reader:
#                 print(joueur)
#                 self.players.append(player(joueur["nom"],joueur["number"],joueur["goals"],joueur["assists"]))
#     def players_stats(self):
#         print("...............Classements meilleur buteur.................")
#         self.players.sort(key=lambda player:player.goals,reverse=True)
#         for i,  joueur in enumerate(self.players, start=1):
#             print(f"{i}- {joueur.nom} {joueur.goals} ")

#         print("...............Classements meilleur passeur.................")
#         self.players.sort(key=lambda player:player.assists,reverse=True)
#         for i,  joueur in enumerate(self.players, start=1):
#             print(f"{i}- {joueur.nom} {joueur.assists} ")    

#     def match(self,scorers,assisters):
#         self.nb_match+=1
#         for player in scorers:
#             joueur=next((joueur for joueur in self.players if player.strip().lower()==joueur.nom),None)
#             if joueur==None:
#                 print("joueur non trouvé")
#                 continue
#             else:
#                 joueur.goals+=1    
#         for player in assisters:
#             joueur=next((joueur for joueur in self.players if player.strip().lower()==joueur.nom),None)
#             if joueur==None:
#                 print("joueur non trouvé")
#                 continue
#             else:
#                 joueur.assists+=1   
#     def actualiser(self,fichier):
#         with open(fichier,"w")as file:
#             champs=["nom","number","goals","assists"]     
#             writer=csv.DictWriter(file,champs)
#             writer.writeheader()
#             for player in self.players:
#                 writer.writerow({"nom":player.nom,"number":player.number,"goals":player.goals,"assists":player.assists})       

# t=psg_team()
# t.charger_team("psg_player.csv")
# t.match(["doue","dembele","demele"],["kvara","vitinha"])

# t.match(["joao","joao","joao"],["dembele","vitinha"])
# t.match(["hakimi","pacho","vitinha"],["zaire","doue","mendes"])
# t.match(["barcola","barcola","demele"],["mendes","vitinha","kvara"])
# t.match(["ramos","kvara","demele"],["joao","vitinha","barcola"])

# t.players_stats()
# t.actualiser("psg_player.csv")


class Player:
    def __init__(self,name,number,goals=0,assists=0):
        self.name=name.strip().lower()
        self.number=int(number)
        self.goals=goals
        self.assists=assists

    def __repr__(self):
        return f"{self.name} (#{self.number}) G:{self.goals} A:{self.assists}"
    
    def score(self):
        self.goals+=1
    def assist(self):
        self.assists+=1

    def to_dict(self):
        return {"name":self.name,"number":self.number,"goals":self.goals,"assists":self.assists}        

class Team:
    def __init__(self):
        self.players={}

    def add_player(self,player):
        if player.name in self.players:
            print("joueur déjà existant")
        else:
            self.players[player.name]=player

    def get_player(self,name):
        return self.players.get(name.strip().lower(),None)

    def score_goal(self,name):
        joueur=self.get_player(name)
        if joueur:
            joueur.score()
        else:
            print("joueur non trouvé")

    def assist_goal(self,name):
        joueur=self.get_player(name)
        if joueur:
            joueur.assist()
        else:
            print("joueur non trouvé")

    def show_rankings(self):
        print("Classement des buteurs:")
        for player in sorted(self.players.values(), key=lambda p: p.goals, reverse=True):
            print(f"{player.name} - {player.goals} buts")
        print("\nClassement des passeurs:")
        for player in sorted(self.players.values(), key=lambda p: p.assists, reverse=True):
            print(f"{player.name} - {player.assists} assists")

p=Player("messi",10)
print(p)
p.score()
p.assist()
print(p)
print(p.to_dict())