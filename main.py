from pyscript import display, document


club_A = {"Cabatingan", "Galang", "Ledesma",}
club_B = {"Canete", "Baylon", "Villegas"}

display(club_A | club_B, target='output') 
display(club_A & club_B, target='output') 
display(club_A -club_B, target='output') 
display(club_A ^ club_B, target='output') 
