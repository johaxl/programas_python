dato = {
        "NOMBRE":"JUAN",
        "EDAD":34,
        "CEDULA":1750615793
    }
print(dato)
dato1 = dict({
        ('NOMBRE','JUAN'),
        ('EDAD',34),
        ('CEDULA',1550615793)
    })
print(dato1)
dato2 = dict(
        NOMBRE ='JUAN',
        EDAD =34,
        CEDULA =1550615793
    )
print(dato2)
print(dato['NOMBRE'])
print(dato.get('NOMBRE'))
dato['NOMBRE'] = 'Pedro'
dato['SEXO'] = 'Masculino'
print("El usuario es: ", " , ".join(str(x) for x in (dato.values())))
for x in dato:
    print(x)
for t in dato:
    print(dato[t])
for k,v in dato.items():
    print(k,v)
for i in(dato.keys()):
         print(i)
for q in(dato.values()):
    print(q)
for i in dato:
    print(f"{i}: {dato[i]}")
