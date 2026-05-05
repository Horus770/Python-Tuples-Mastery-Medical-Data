# -----------------------------------------
#            <<    Tuples     >>
# -----------------------------------------
# [1] Tuple Items Are Enclosed in Parentheses
# [2] You Can Remove The Parentheses If You Want
# [3] Tuple Are Orders, To Use Index To Access Item
# [4] Tuple Are Immutable => You Can't Add, Delete
# [5] Tuple Items Is Not Unique
# [6] Tuple Can Have Different Data Types
# [7] Operators Used In Strings And Lists Available In Tuples 
# -----------------------------------------

# Tuple Syntax & Type Test

ICU_1 = ("Ventilators", "Monitors", "Defibrillators", "Suction Devices", "Infusion/Syringe Pumps")
ICU_2 = "Ventilators", "Monitors", "Defibrillators", "Suction Devices", "Infusion/Syringe Pumps"

print(ICU_1)
print(ICU_2)

print(type(ICU_1))
print(type(ICU_2))

# Tuple Indexing

Horus = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(Horus[0])                 # 1
print(Horus[2])                 # 3
print(Horus[-2])                # 9
print(Horus[-6])                # 5

# Tuple Assign Values

Ultrasound = (1, 2, 3, 4, 5)
# Ultrasound[1] = "Two"
# print(Ultrasound)             # 'tuple' object does not support item assignment

# Tuple Items

Ultrasound = ("Echocardiogram", "Abdominal/Pelvic", "Echocardiogram", 15, 29, 89.7, False)
print(Ultrasound[2])            # Echocardiogram
print(Ultrasound[-1])           # False
print(Ultrasound[-3])           # 29

# Tuple With One Element

Autoclave_1 = ("Vertical")   
Autoclave_2 = "Vertical"
print(type(Autoclave_1))        # String
print(type(Autoclave_2))        # String

Autoclave_1 = ("Vertical",)
Autoclave_2 = "Vertical",
print(type(Autoclave_1))        # Tuple
print(type(Autoclave_2))        # Tuple
print(len(Autoclave_1))         # 1
print(len(Autoclave_2))         # 1

# Tuple Concatenation

Vertical = (1, 2, 3, 4, 5)
Horizontal = (6, 7, 8, 9, 10)
Portable = Vertical + Horizontal
Autoclave = Vertical + ("Class B", "Class S", "Class N", True) + Horizontal

print(Portable)                 # (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(Autoclave)                # (1, 2, 3, 4, 5, "Class B", "Class S", "Class N", True, 6, 7, 8, 9, 10)

# Tuple, String, list Repeat (*)

myTuple = ("A", "B")
myString = "Horus"
mylist = [1, 2]

print(myTuple * 2)              # ("A", "B", "A", "B")
print(myString * 2)             # HorusHorus
print(mylist * 2)               # [1, 2, 1, 2]

# Methods => count()

Ventilator = (1, 2, 3, 4, 5, 4, 6, 7, 4, 8, 9)
print(Ventilator.count(4))   # 3

# Methods => index()

Defibrillator = (1, 2, 3, 4, 5, 4, 6, 7, 4, 8, 9)
# print(Defibrillator.index(5))        # 4
print(f"The Position Of Index Is: {Defibrillator.index(5)}")                 # The Position Of Index Is: 4
print("The Position Of Index Is: {}".format(Defibrillator.index(5)))         # The Position Of Index Is: 4

# Tuple Destruct

a = ("A", "B", "C")
x, y, z = a
print(x)              # A
print(y)              # B
print(z)              # C

a = ("A", "B", 4, "C")
x, y, _, z = a                      #   ملحوظة: هنا الـ ( _ ) حلت مكان ( 4 ) 
print(x)              # A
print(y)              # B
print(z)              # C








