from entities.Pieza import Pieza
from entities.Sistema import Sistema
from entities.Cliente import ClienteParticular
from entities.Cliente import Empresa
from entities.Maquina import Maquina
from entities.Pedido import Pedido
from entities.Reposicion import Reposicion
from entities.Requerimiento import Requerimiento
from exceptions.ClienteYaExiste import ClienteYaExiste
from exceptions.PiezaYaExiste import PiezaYaExiste
from exceptions.MaquinaYaExiste import MaquinaYaExiste
from datetime import datetime

def recibir_int(mensaje):
    while True:
        try:
            dato = int(input(mensaje))
            if dato>=0:
                return dato
            else:
                print("Ingrese un número natural")
        except ValueError:
            print("Ingrese un número")

def recibir_str(mensaje):
    while True:
        dato = input(mensaje)
        if dato == "" or dato == " ":
            print("Ingrese un valor")
        else:
            return dato

def pieza_repetida (mensaje):
    while True:
        try:
            descripcion = recibir_str(mensaje)
            for p in s.piezas:
                if p.descripcion.lower().strip() == descripcion.lower().strip():
                    raise PiezaYaExiste
            return descripcion
        except PiezaYaExiste:
            print(("Ya existe una pieza con esa descripción"))

def maqina_repetida (mensaje):
    while True:
        try:
            descripcion = recibir_str(mensaje)
            for m in s.maquinas:
                if m.descripcion.lower().strip() == descripcion.lower().strip():
                    raise MaquinaYaExiste
            return descripcion
        except MaquinaYaExiste:
            print("Esa máquina ya existe.")

def clienteP_repetido(mensaje):
    while True:
        try:
            cedula = recibir_str(mensaje)
            for c in s.clientes:
                if empresaOpart(c) == "Particular" and c.cedula == cedula:
                    raise ClienteYaExiste
            return cedula
        except ClienteYaExiste:
            print("Ya existe un cliente con esa cedula")
            
def empresa_repetida_rut(mensaje):
    while True:
        try:
            rut = recibir_str(mensaje)
            for c in s.clientes:
                if empresaOpart(c) == "Empresa" and c.rut == rut:
                    raise ClienteYaExiste
            return rut
        except ClienteYaExiste:
            print("Ya existe una empresa con ese rut")

def empresa_repetida_nombre(mensaje):
    while True:
        try:
            nombre = recibir_str(mensaje)
            for c in s.clientes:
                if empresaOpart(c) == "Empresa" and c.nombre == nombre:
                    raise ClienteYaExiste
            return nombre
        except ClienteYaExiste:
            print("Ya existe una empresa con ese nombre")

def empresa_repetida_web(mensaje):
    while True:
        try:
            web = recibir_str(mensaje)
            for c in s.clientes:
                if empresaOpart(c) == "Empresa" and c.web == web:
                    raise ClienteYaExiste
            return web
        except ClienteYaExiste:
            print("Ya existe una empresa con esa web")

def crear_pieza(s):
    descripcion = pieza_repetida("Descripción de la pieza: ")
    costo = float(recibir_int("Costo unitario (USD): "))
    lote = recibir_int("Tamaño del lote al reponer: ")
    cantidad = input("Cantidad disponible: ")
    if cantidad == "":
        cantidad = 0
    elif cantidad.isdigit() == False:
        cantidad = recibir_int("Cantidad disponible: ")
    elif cantidad.isdigit() == True:
        cantidad = int(cantidad)
    codigo = len(s.piezas)
    reposiciones = []
    p = Pieza(codigo, descripcion, costo, lote, cantidad, reposiciones)
    print(p)
    s.piezas.append(p)

def buscar_maquinaOpieza(vector, codigo):
    for i in vector:
        if i.codigo == codigo:
            return i 
    return None
            
def crear_maquina (s):
    while True:
        if len(s.piezas)!= 0:
            requerimientos = []
            codigo = len(s.maquinas)
            descripcion = maqina_repetida("Descripción de la máquina: ")
            maq = Maquina(codigo,descripcion,requerimientos)
            a = True
            while a==True:
                agregar_req = input("Desea agregar pieza? s/n ").strip().lower()
                if agregar_req == "si" or agregar_req == "s":
                    agregadas = [req.pieza.codigo for req in maq.requerimientos]
                    disponibles = [pieza for pieza in s.piezas if pieza.codigo not in agregadas]
                    if len(disponibles)!=0:
                        for i in range(len(disponibles)):
                            print(f"Pieza {i+1}")
                            print(disponibles[i])
                        cpieza = recibir_int("Ingrese el código de la pieza: ")
                        cant = recibir_int("Cantidad: ")
                        pieza = buscar_maquinaOpieza(disponibles, cpieza)
                        if pieza!= None:
                            req = Requerimiento(maq, pieza, cant)
                            maq.requerimientos.append(req)
                        else:
                            print("Esa no está en la lista")
                    else:
                        print("No hay más piezas para agregar")
                        a = False  
                elif agregar_req == "n" or agregar_req == "no": 
                    if len(maq.requerimientos) == 0:
                        print("Debes incluir al menos una pieza")
                    else:
                        a = False
                else:
                    print ("Solo s/n")
            s.maquinas.append(maq)    
            break
        else:
            print("No podes crear una máquina sin piezas")
            break
            
def nuevo_clienteP(s):
    id = len(s.clientes)
    cedula = clienteP_repetido("Cédula: ")
    nombre = recibir_str("Nombre completo: ")
    telefono = recibir_str("Teléfono: ")
    correo = recibir_str("Correo electrónico: ")
    cp = ClienteParticular(id, telefono, correo, cedula, nombre)
    s.clientes.append(cp)

def nueva_empresa(s):
    id = len(s.clientes)
    rut = empresa_repetida_rut("RUT: ")
    nombre = empresa_repetida_nombre("Nombre: ")
    web = empresa_repetida_web("Página web: ")
    telefono = recibir_str("Teléfono de contacto: ")
    correo = recibir_str("Correo electrónico de contacto: ")
    emp = Empresa(id, telefono, correo, rut, nombre, web)
    s.clientes.append(emp)

def empresaOpart (cliente):
    if isinstance(cliente, Empresa):
        return "Empresa"
    elif isinstance(cliente, ClienteParticular):
        return "Particular"

def crear_pedido (s):
    if len(clientes)!= 0 and len(maquinas)!=0:
        for i in range(len(s.clientes)):
            print(f"{i+1}.", end=" ")
            print(s.clientes[i].nombre)
        while True:
            c = recibir_int("Ingrese el número del cliente: ")
            if 1 <= c <= len(s.clientes):
                cli = s.clientes[c-1]
                break
            else:
                print("Ese no es uno de los números de la lista")
        for i in range(len(s.maquinas)):
            print(f"{i+1}.", end=" ")
            print(s.maquinas[i].descripcion)
        while True:
            m = recibir_int("Ingrese el número de la maquina: ")
            if 1 <= m <= len(s.maquinas):
                maq = s.maquinas[m-1]
                break
            else:
                print("Ese no es uno de los números de la lista")
        fecha_recibido = datetime.now().replace(microsecond=0)
        costo = maq.costo_produccion()
        if maq.disponibilidad() == True:
            fecha_entregado=datetime.now().replace(microsecond=0)
            print("El pedido fue entregado")
            pedido = Pedido(cli, maq, fecha_recibido, fecha_entregado, "entregado")
            print(f"El precio es {pedido.precio(costo)} USD")
            s.pedidos.append(pedido)
            pedido.actualizar_stock()
        else:
            print("No hay disponibilidad, el pedido queda pendiente")
            fecha_entregado= "-"
            pedido = Pedido(cli, maq, fecha_recibido, fecha_entregado, "pendiente")
            print(f"El precio es {pedido.precio(costo)} USD")
            s.pedidos.append(pedido)
    else:
        print("Debe ingresar un cliente y/o una máquina primero")

def entregar(s):
    for i in s.pedidos:
        if i.estado=="pendiente":
            if i.maquina.disponibilidad() == True:
                i.entregar()
                i.actualizar_stock()
                print(f"Pedido entregado a {i.cliente.nombre} de la máquina {i.maquina.descripcion}.")
            else:
                print(f"No hay stock suficiente para entregar el pedido de {i.cliente.nombre} para la máquina {i.maquina.descripcion}.")

def reposicion(s):
    for i in s.piezas:
        print(i)
    codigo = recibir_int("Ingrese código de pieza: ")
    pieza = buscar_maquinaOpieza(s.piezas, codigo)
    cant_lotes = recibir_int("Ingrese cantidad de lotes: ")
    fecha_reposicion = datetime.now().replace(microsecond=0)
    reposicion = Reposicion(pieza, cant_lotes, fecha_reposicion)
    pieza.reposiciones.append (reposicion)
    print (f"El costo es de: {reposicion.costo(cant_lotes)} USD")
    reposicion.actualizar_stock()
    print(f"La disponibilidad es {pieza.cantidad} piezas")
    entregar(s)

#Listar

def listar_clientes(s):
    # Tabla de Empresas
    print("\nEmpresas:")
    print("{:<5} {:<20} {:<15} {:<25} {:<15} {:<25}".format("ID", "Nombre", "RUT", "Web", "Teléfono", "Correo"))
    print("-" * 110)
    for i in s.clientes:
        if empresaOpart(i) == "Empresa":
            print("{:<5} {:<20} {:<15} {:<25} {:<15} {:<25}".format(i.id, i.nombre, i.rut, i.web, i.telefono, i.correo))
    # Tabla de Particulares
    print("\nClientes particulares:")
    print("{:<5} {:<20} {:<15} {:<15} {:<25}".format("ID", "Nombre", "Cédula", "Teléfono", "Correo"))
    print("-" * 85)
    for i in s.clientes:
        if empresaOpart(i) == "Particular":
            print("{:<5} {:<20} {:<15} {:<15} {:<25}".format(i.id, i.nombre, i.cedula, i.telefono, i.correo))

def listar_pedidos(s):
    filtrar = input("Filtrar por estado entregado o pendiente? (s/n): ").lower().strip()
    if filtrar == "s" or filtrar == "si":
        print("1. Entregados\n2. Pendientes")
        opc = int(input("Elija una opción: "))
        if opc == 1:
            print("\nPedidos entregados:")
            print("{:<20} {:<20} {:<25} {:<25}".format("Cliente", "Máquina", "Fecha entregado", "Fecha recibido"))
            print("-" * 90)
            for i in s.pedidos:
                if i.estado == "entregado":
                    print("{:<20} {:<20} {:<25} {:<25}".format(i.cliente.nombre, i.maquina.descripcion, str(i.fecha_entregado), str(i.fecha_recibido)))
        elif opc == 2:
                    print("\nPedidos pendientes:")
                    print("{:<20} {:<20} {:<25}".format("Cliente", "Máquina", "Fecha recibido"))
                    print("-" * 65)
                    for i in s.pedidos:
                        if i.estado == "pendiente":
                            print("{:<20} {:<20} {:<25}".format(i.cliente.nombre, i.maquina.descripcion, str(i.fecha_recibido)))
    elif filtrar == "n" or filtrar == "no":
        print("\nTodos los pedidos:")
        print("{:<20} {:<20} {:<25} {:<25} {:<12}".format("Cliente", "Máquina", "Fecha entregado", "Fecha recibido", "Estado"))
        print("-" * 110)
        for i in s.pedidos:
            print("{:<20} {:<20} {:<25} {:<25} {:<12}".format(i.cliente.nombre, i.maquina.descripcion, str(i.fecha_entregado), str(i.fecha_recibido), i.estado))
    else:
        print("Ingrese solo 's' o 'n'")

def redondear_arriba(n):
    entero = int(n)
    if n > entero:
        return entero + 1
    return entero

def listar_piezas(s):
    print("\n{:<20} {:<15} {:<30} {:<30}".format("Cantidad disponible", "Tamaño de lote", "Piezas faltantes", "Lotes recomendados"))
    print("-" * 89)
    for pieza in s.piezas:
        pedidos_pendientes = 0
        for pedido in s.pedidos:
            if pedido.estado == "pendiente":
                for req in pedido.maquina.requerimientos:
                    if req.pieza.codigo == pieza.codigo:
                        pedidos_pendientes += req.cantidad
        # Mostrar la cantidad disponible como mínimo 0
        disponible = max(0, pieza.cantidad)
        # Calcular faltantes: solo si los pedidos superan el stock
        faltan = max(0, pedidos_pendientes - disponible)
        # Calcular lotes recomendados solo si faltan piezas
        lotes = redondear_arriba(faltan / pieza.lote) if faltan > 0 else 0
        print("{:<20} {:<15} {:<30} {:<30}".format(disponible, pieza.lote, faltan, lotes))

def listar_maquinas(s):
    print("\n{:<20} {:<15} {:<15} {:<15}".format("Maquina", "Costo", "Precio", "Disponibilidad"))
    print("-" * 70)
    for i in s.maquinas:
        maquina = i.descripcion 
        if i.disponibilidad() == True:
            disponibilidad = "SI"
        else:
            disponibilidad = "NO"
        costo = i.costo_produccion()
        precio = costo*(3/2)
        print ("{:<20} {:<15} {:<15} {:<15}".format(maquina,costo, precio, disponibilidad))


def contabilidad (s):
    costo_total = 0
    ingreso_total = 0
    for i in s.pedidos:
        if i.estado == "entregado":
            costo_total += i.maquina.costo_produccion()
            ingreso_total += i.precio(costo_total)
    ganancia = ingreso_total - costo_total
    imp_ganancia = ganancia*0.25
    ganancia_final = ganancia - imp_ganancia
    print (f" Costo total: {costo_total} USD\n Ingreso total: {ingreso_total} USD\n Ganancia: {ganancia} USD\n Impuesto a la ganancia: {imp_ganancia} USD\n Ganancia total: {ganancia_final} USD")
    
    


if __name__=="__main__":
    
    piezas = []
    clientes = []
    maquinas = []
    pedidos = []
    s = Sistema(maquinas, clientes, pedidos, piezas)

    while True:
        try:
            print("Menú:\n 1: Registrar\n 2: Listar\n 3: Salir del sistema")
            opc = recibir_int("Elija una opción del menú: ")
            if opc == 1:
                seguir = True
                while seguir:
                    print(" 1. Pieza\n 2. Máquina\n 3. Cliente\n 4. Pedido\n 5. Reposición\n 6. Salir")
                    opc1 = recibir_int("Elija una opción del menú: ")
                    match opc1:
                        case 1:
                            crear_pieza(s)
                        case 2:
                            crear_maquina (s)
                        case 3:
                            print("Tipo: ")
                            print("     1.Cliente Particular")
                            print("     2. Empresa")
                            tipo = int(input(" "))
                            if tipo == 1:
                                nuevo_clienteP(s)
                            elif tipo== 2:
                                nueva_empresa(s)
                            else:
                                print("Eso no es una opción")
                        case 4:
                            crear_pedido (s)
                        case 5:
                            reposicion(s)
                        case 6:
                            seguir=False
                        case _:
                            print("Ingrese solo uno de los numeros de la lista")
            elif opc== 2:
                seguir = True
                while seguir:
                    print (" 1. Clientes\n 2. Pedidos\n 3. Máquinas\n 4. Piezas\n 5. Contabilidad\n 6. Salir")
                    opc1 = int(input("Elija una opción del menú: "))
                    match opc1:
                        case 1:
                            listar_clientes(s)
                        case 2:
                            listar_pedidos(s)
                        case 3:
                            listar_maquinas(s)
                        case 4:
                            listar_piezas(s)
                        case 5:
                            contabilidad(s)
                        case 6:
                            seguir=False
            elif opc == 3:
                print("Hasta la próxima!")
                break
            else:
                print("Ingrese solo uno de esos números")
        except (TypeError, IndexError) as e:
            print(f"Error! {e.args[0]}")
        except Exception as e:
            print(f"Error inesperado: {e}")