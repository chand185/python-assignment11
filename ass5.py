talents= float (input("enter the talents:"))
pounds = float (input ("enter the pounds:"))
lots= float (input ("enter the lots:"))
# convert everything into grams
total_grams =(talents*20*32*13.3)+(pounds*32*13.3)+(lots*13.3)
# convert grams into kilograms and remaining grams
kilogram = int(total_grams // 1000)
grams = total_grams % 1000
print("The weight of modren units ")
print(kilogram,"kilograms and ",round(grams,2), "grams.")
