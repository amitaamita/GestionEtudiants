class Etudiant:
    def __init__(self, matricule, nom, prenom, age, classe, moyenne):
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom
        self.age = age
        self.classe = classe
        self.moyenne = moyenne

    def __str__(self):
        return f"{self.matricule} | {self.nom.upper()} {self.prenom} | {self.classe} | Moy: {self.moyenne}"