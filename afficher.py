import sqlite3

conn=sqlite3.connect("championnat.db")
cursor=conn.cursor()

cursor.execute("create table if not exists equipes (id integer primary key autoincrement,nom text, points int,dg int,bm int,bc int)")
cursor.execute("create table if not exists matchs (id integer primary key autoincrement, team1 text,bm1 int, team2 text,bm2 int)")
# equipe=[
#     ("PSG",0,0,0,0),
#     ("OM",0,0,0,0),
#     ("LENS",0,0,0,0),
#     ("Monaco",0,0,0,0)
# ]
# match=[
#     ("PSG",3,"LENS",1),
#     ("OM",4,"Monaco",2)
# ]
# cursor.executemany("insert into equipes (nom,points,dg,bm,bc) values(?,?,?,?,?)",equipe)
# cursor.executemany("insert into matchs (team1,bm1,team2,bm2)",match)
cursor.execute("select * from equipes")
team= cursor.fetchall()
cursor.execute("select * from matchs")
game=cursor.fetchall()
for ligne in team :
    print(ligne)
for ligne in game:
    print(ligne)
conn.close()    