# Paprasa lietotājam ievadīt platumu un garumu
platums = float(input("Ievadi platumu: "))
garums = float(input("Ievadi garumu: "))

P = 2 * platums + 2 * garums  # perimetra aprēķins

# Izdrukā nepieciešamo apžogojuma daudzumu metros.
print("Nepieciešami", P, "m apžogojuma.")
