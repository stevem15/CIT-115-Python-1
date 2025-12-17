sName = input( "What is your name? " )

sWeight = input( "What is your weight? " ) 

f = float
fo = format
"simplified float and format"
"planet constants"
murcury_w = f(sWeight) * .38
print(sName, "here are your weights on our Solar System's planets: ")
print("Weight on Mercury:", fo(f(murcury_w), "10.2f"))
print("Weight on Venus:", fo(f(f(sWeight) * 0.91), "10.2f"))
print("Weight on our Moon:", fo(f(f(sWeight) * 0.165), "10.2f"))
print("Weight on Mars:", fo(f(f(sWeight) * 0.38), "10.2f"))
print("Weight on Jupiter:", fo(f(f(sWeight) * 2.34), "10.2f"))
print("Weight on Saturn:", fo(f(f(sWeight) * 0.93), "10.2f"))
print("Weight on Uranus:", fo(f(f(sWeight) * 0.92), "10.2f"))
print("Weight on Neptune:", fo(f(f(sWeight) * 1.12), "10.2f"))
print("Weight on Pluto:", fo(f(f(sWeight) * 0.066), "10.2f") )

'figuring out the way to create the line breaks between the weights of the planets Friday the 5th 1:44am'
'2:09am, calling it a night, will have to do research tmrw on how to format it this way'
'I FINALLY UNDERTAND HOW TO GET THE WEIGHTS IN DIFFERENT LINES today on Friday the 5th 2:37pm, thanks to the challange code video'
