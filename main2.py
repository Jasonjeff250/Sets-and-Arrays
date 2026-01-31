setx = {"green", "blue"}
sety = {"blue", "yellow"}
print("Original set elements:")
print(setx)
print(sety)
print("\nInteraction of two said sets:")
setz = setx.intersection(sety)
print(setz)
setm=setx.difference(sety)
print(setm)
seto = {"red","green"}
setp= seto.symmetric_difference(sety)