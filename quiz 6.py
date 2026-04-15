def get_value(line,index):
    values=line.split(",")
    return values[line]

record="A,B,C,D,E,F,G,H"
field="D"
value=get_value(record,field)
print(value)