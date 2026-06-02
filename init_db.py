import sqlite3

conn=sqlite3.connect("championnat.db")
cursor =conn.cursor()

cursor.execute("create table if not exists equipes (id int primary key,nom text,points int,dg int,bm int,bc int)")
cursor.execute("create table if not exists matchs (id int primary key,team1 text,bm1 int,team2 text,bm2 int)")
# equipes=[
#   ("PSG",0,0,0,0),
#   ("OM",0,0,0,0),
#   ("LENS",0,0,0,0),
#   ("Monaco",0,0,0,0),.
# ]

# cursor.executemany("INSERT into equipes(nom,points,dg,bm,bc) values(?,?,?,?,?)",equipes)
# conn.commit()#ssauvegarder les insertions
match=[
    ("PSG",3,"LENS",1),
    ("OM",4,"MONACO",3),
]
cursor.executemany("Insert into matchs (team1,bm1,team2,bm2) values (?,?,?,?)",match)
conn.commit()

conn.close()    