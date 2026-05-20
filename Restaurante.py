import mysql.connector


conexion = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "123456789",
    database = "restaurante_db"
)

cursor = conexion.cursor()

print("Bienvenido al sistema de restaurante")

while True:
    print("1- Agregar plato")
    print("2- Eliminar plato")
    print("3- Mostrar menu actual")
    print("4- Salir")
    opcion = int(input("Ingresa la opcion que deseas: "))


    if opcion == 1:
        plato = input("Ingresa el nombre del nuevo platillo a agregrar: ").strip
        if plato:
            sql = "INSERT INTO menu plato (nombre) VALUES (%s)"
            valores = (plato,)

            cursor.execute(sql,valores)
            cursor.commit()
            print("El plato ha sido agregado exitosamente")
        else:
            print("El plato no ha podido ser agregado")


    elif opcion == 2:
        plato =input("Ingresa el nombre del platillo a eliminar").strip
        if plato:
            sql = "DELETE FROM menu WHERE %s"
            valores (plato,)
            
            cursor.execute(sql,valores)
            cursor.commit()
            print("El plato ha sido eliminado correctamente")

        else:
            print("Ha ocurrido un error")
    elif opcion == 3:
        cursor.execute("Select * from menu")
        for menu in plato:
            print(plato[0]+plato)
            print("")

    elif opcion == 4:
        break
    else:
        print("Elige una opcion valida (1 a 4)")


cursor.close()
conexion.close()