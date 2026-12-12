x=42
y=[1,2,3]
z=(5,6,7)

print(f"{'Value':<20}{'Type':<20}{'Memory Address':<20}")
print("-"*60)

for var in(x,y,z):
    value=var
    var_type = type(var)._name_
    mem_addr = id(var)
    print(f"{value:<20}{var_type:<20}{mem_addr:<20}")
     