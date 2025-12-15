#kirjutada programm, mis küsib kasutajalt nime ja tervitab teda nimepidi.

#Algus
#küsib kasutajalt eesnime
#salvestab väärtus muutujasse first_name
#väljastab tervitust: "Hello, <eesnimi>!"
#lõpp


first_name = input("Enter your first name:")
#print("Hello, " + first_name + "!")
 
#f-string
print(f"Hello, {first_name}!")

#tehke nii, et programm küsiks kasutajalt mitte ainult eesnime, vaid ka perekonnanime ning tervitaks teda nime ja perekonnanimega.
