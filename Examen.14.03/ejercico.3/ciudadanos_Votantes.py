import json


datos = [
    {"Departamento":"Cauca","Cantidad_Votantes_Hombres":517737,"Cantidad_Votantes_Mujeres":536253},
    {"Departamento":"Huila","Cantidad_Votantes_Hombres":436929,"Cantidad_Votantes_Mujeres":449631},
    {"Departamento":"Valle","Cantidad_Votantes_Hombres":1707880,"Cantidad_Votantes_Mujeres":1939181},
    {"Departamento":"Nariño","Cantidad_Votantes_Hombres":569634,"Cantidad_Votantes_Mujeres":610742},
    {"Departamento":"Tolima","Cantidad_Votantes_Hombres":557750,"Cantidad_Votantes_Mujeres":586819},
    {"Departamento":"Antioquia","Cantidad_Votantes_Hombres":2446140,"Cantidad_Votantes_Mujeres":2668546},
    {"Departamento":"Caldas","Cantidad_Votantes_Hombres":385821,"Cantidad_Votantes_Mujeres":425754},
    {"Departamento":"Quindio","Cantidad_Votantes_Hombres":231180,"Cantidad_Votantes_Mujeres":253303},
    {"Departamento":"Meta","Cantidad_Votantes_Hombres":400677,"Cantidad_Votantes_Mujeres":413858},
    {"Departamento":"Putumayo","Cantidad_Votantes_Hombres":125714,"Cantidad_Votantes_Mujeres":120412}
]


with open("elecciones.json","w",encoding="utf-8") as archivo:
    json.dump(datos, archivo, indent=4)

print("archivo elecciones.json creado")


with open("elecciones.json","r",encoding="utf-8") as archivo:
    info = json.load(archivo)

resultado = []

for d in info:
    hombres = d["Cantidad_Votantes_Hombres"]
    mujeres = d["Cantidad_Votantes_Mujeres"]

    if mujeres > hombres:
        total = hombres + mujeres

        nuevo = {
            "Departamento": d["Departamento"],
            "Cantidad_Votantes_Hombres": hombres,
            "Cantidad_Votantes_Mujeres": mujeres,
            "Total_Votantes": total,
            "Porcentaje_Hombres": round(hombres/total,2),
            "Porcentaje_Mujeres": round(mujeres/total,2)
        }

        resultado.append(nuevo)

with open("mayoria_mujeres_departamento.json","w",encoding="utf-8") as archivo:
    json.dump(resultado, archivo, indent=4)

print("archivo mayoria_mujeres_departamento.json creado")