import random
import re


# ------------------ DATOS INICIALES ------------------
especiales = ["@", "#", "$", "%", "&", "*"]
ABC = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
abc = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
num = ["0","1","2","3","4","5","6","7","8","9"]

colegio = "ADSO.COM"
usuario_cor = "adso123"
contraseña_cor = "3174404"

# validaciones (coordinador ingresa documentos válidos)
lista_profe = []      
lista_estu = []       
mensajes_cor_profe = []     
mensajes_cor_estu = []
# usuarios/contraseñas creados por el sistema (paralelos)
lista_usuarios_estu = []   
lista_contra_estu = []    
lista_usuarios_profe = []
lista_contra_profe = []

materias = ["Matemáticas","Español","Inglés","Arte","Sociales","Religion"]
nombres_cursos = ["6°","7°","8°","9°","10°","11°"]
cursos = nombres_cursos[:]  # alias usado en mensajes
todos_los_cursos = [[],[],[],[],[],[]]
# profesores_data: lista de listas: [usuario, contraseña, nombre_mostrar, materia, curso_asignado]
profesores_data = []
estudiantes_por_curso = [[],[],[],[],[],[]]
estudiantes_por_curso = [[], [], [], [], [], []]
notas_por_curso = [[], [], [], [], [], []]       # 6 cursos
solicitudes_habilitacion = [[], [], [], [], [], []]   
ganaron=[]
perdieron=[]
bloqueados=[] #documento de usuarios bloqueados 



# ------------------ PROGRAMA PRINCIPAL ------------------
while True:
    # MENU PRINCIPAL
    while True:
        try:
            print(f"\n========= BIENVENIDO AL COLEGIO {colegio} =========")
            print("1. Registrarse")
            print("2. Iniciar sesión")
            print("3. Salir")
            opcion = int(input("¬ "))
            if opcion in [1,2,3]:
                break
            else:
                print("Elija 1, 2 o 3.")
        except ValueError:
            print("Ingrese un número válido.")

    # ----------------- SALIR -----------------
    if opcion == 3:
        print("Adiós ❤")
        break
        exit("")

    # ----------------- REGISTRO -----------------
    if opcion == 1:
        while True:
            try:
                print("\n========== REGISTRO ==========")
                print("1. Registrarse como estudiante")
                print("2. Registrarse como profesor")
                reg = int(input("¬ "))
                if reg in [1,2]:
                    break
            except ValueError:
                print("Ingrese 1 o 2.")
        # REGISTRO ESTUDIANTE
        if reg == 1:
            print("\n--- Registro Estudiante ---")
            # pedir documento y validar formato
            while True:
                doc_est = input("Ingrese numero de documento (6-10 dígitos): ").strip()
                if re.fullmatch(r"\d{6,10}", doc_est):
                    break
                else:
                    print("Error: debe contener entre 6 y 10 dígitos.")
            # si documento está validado (coordinador lo agregó), permitir registro y crear usuario+contraseña
            if doc_est in lista_estu:
                while True:
                    nom1 = input("Ingrese primer nombre: ").strip().lower()
                    if re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúñÑ ]{2,}", nom1):
                        print("Nombre válido.")
                        break
                    else:
                        print("El nombre solo debe contener letras.")
                while True:
                    nom2 = input("Ingrese segundo nombre: ").strip().lower()
                    if re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúñÑ ]{2,}", nom2):
                        print("Nombre válido.")
                        break
                    else:
                        print("El nombre solo debe contener letras.")
                while True:
                    ape = input("Ingrese apellido: ").strip().lower()
                    if re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúñÑ ]{2,}", ape):
                        print("Nombre válido.")
                        break
                    else:
                        print("El nombre solo debe contener letras.")
                if nom1 == "" or nom2 == "" or ape == "":
                    print("Debe ingresar primer nombre, segundo nombre y apellido.")
                else:
                    usuario_est = nom1[0] + nom2[0] + ape
                    # evitar duplicados
                    if usuario_est in lista_usuarios_estu or usuario_est in lista_usuarios_profe :
                        usuario_est = usuario_est + random.choice(especiales)

                    m = ""
                    for i in range(2):
                        m += random.choice(ABC)
                    for i in range(2):
                        m += random.choice(abc)
                    for i in range(2):
                        m += random.choice(num)
                    for i in range(1):
                        m += random.choice(especiales)
                    lista_usuarios_estu.append(usuario_est)
                    lista_contra_estu.append(m)
                    print("Registro exitoso.")
                    print("Usuario:", usuario_est)
                    print("Contraseña:", m)
            else:
                print("Documento no encontrado (aún no validado por coordinador).")
                while True:
                    try:
                        men = int(input("Desea enviar mensaje al coordinador para validar su documento? 1) SI  2) NO: "))
                        if men in [1,2]:
                            break
                    except ValueError:
                        print("Ingrese 1 o 2.")
                if men == 1:
                    while True:
                        mensaje = input("Ingrese el mensaje para el coordinador (documento): ").strip()
                        if mensaje != "":
                            mensajes_cor_estu.append(mensaje)
                            print("Mensaje enviado.")
                            break
                        else:
                            print("Mensaje vacío. Intente de nuevo.")
                else:
                    print("Espere la validación del coordinador.")

        # REGISTRO PROFESOR
        elif reg == 2:
            print("\n--- Registro Profesor ---")
            while True:
                doc_profe = input("Ingrese numero de documento (6-10 dígitos): ").strip()
                if re.fullmatch(r"\d{6,10}", doc_profe):
                    break
                else:
                    print("Error: debe contener entre 6 y 10 dígitos.")
            if doc_profe in lista_profe:
                while True:
                    nom1 = input("Ingrese primer nombre: ").strip().lower()
                    if re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúñÑ ]{2,}", nom1):
                        print("Nombre válido.")
                        break
                    else:
                        print("El nombre solo debe contener letras.")
                while True:
                    nom2 = input("Ingrese segundo nombre: ").strip().lower()
                    if re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúñÑ ]{2,}", nom2):
                        print("Nombre válido.")
                        break
                    else:
                        print("El nombre solo debe contener letras.")
                while True:
                    ape = input("Ingrese apellido: ").strip().lower()
                    if re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúñÑ ]{2,}", ape):
                        print("Nombre válido.")
                        break
                    else:
                        print("El nombre solo debe contener letras.")
                if nom1 == "" or nom2 == "" or ape == "":
                    print("Debe ingresar primer nombre, segundo nombre y apellido.")
                else:
                    usuario_profe = nom1[0] + nom2[0] + ape
                    if usuario_profe in lista_usuarios_profe or usuario_profe in lista_usuarios_estu :
                        usuario_profe = usuario_profe + random.choice(especiales)
                    m = ""
                    for i in range(2):
                        m += random.choice(ABC)
                    for i in range(2):
                        m += random.choice(abc)
                    for i in range(2):
                        m += random.choice(num)
                    for i in range(1):
                        m += random.choice(especiales)
                    nombre_mostrar = nom1.capitalize() + " " + nom2.capitalize() + " " + ape.capitalize()
                    lista_usuarios_profe.append(usuario_profe)
                    lista_contra_profe.append(m)
                    # añadir registro en profesores_data: [usuario, contraseña, nombre_mostrar, materia (""), curso ("")]
                    profesores_data.append([usuario_profe, m, nombre_mostrar, "", ""])
                    print("Profesor registrado correctamente.")
                    print("Usuario:", usuario_profe)
                    print("Contraseña:", m)
            else:
                print("Documento no encontrado (aún no validado por coordinador).")
                while True:
                    try:
                        men = int(input("Desea enviar mensaje al coordinador para validar su documento? 1) SI  2) NO: "))
                        if men in [1,2]:
                            break
                    except ValueError:
                        print("Ingrese 1 o 2.")
                if men == 1:
                    while True:
                        mensaje = input("Ingrese el mensaje para el coordinador (documento): ").strip()
                        if mensaje != "":
                            mensajes_cor_profe.append(mensaje)
                            print("Mensaje enviado.")
                            break
                        else:
                            print("Mensaje vacío. Intente de nuevo.")
                else:
                    print("Espere la validación del coordinador.")

    # ----------------- INICIAR SESION -----------------
    if opcion == 2:
        while True:
            try:
                print("\n¿Como desea iniciar sesion?")
                print("1. Coordinador")
                print("2. Profesor")
                print("3. Estudiante")
                tipo = int(input("¬ "))
                if tipo in [1,2,3]:
                    break
            except ValueError:
                print("Ingrese 1, 2 o 3.")
        # ----------------- COORDINADOR -----------------
        if tipo == 1:
            print("\n--- Inicio sesión Coordinador ---")
            while True:    
                    nom_cor = input("Coordinador ingrese su nombre: ").strip()
                    if re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúñÑ ]{2,}", nom_cor):
                        print("Nombre válido.") 
                        break
                    else:
                        print("El nombre solo debe contener letras y espacios.")
            intentos_cor = 0
            while True:
                usu = input(f"{nom_cor} ingrese su usuario: ").strip()
                cont = input(f"{nom_cor} ingrese su contraseña: ").strip()
                if usu == usuario_cor and cont == contraseña_cor:
                    print("Acceso concedido.")
                    # MENU COORDINADOR
                    while True:
                        while True:
                            try:
                                print("\n===== MENU COORDINADOR =====")
                                print("1. Agregar documentos de estudiantes (validar documentos)")
                                print("2. Agregar documentos de profesores (validar documentos)")
                                print("3. Ver lista de estudiantes validados (documentos)")
                                print("4. Ver mensajes enviados")
                                print("5. Asignar materias a profesores (por usuario)")
                                print("6. Gestionar asignaciones profesor-curso")
                                print("7. Gestionar estudiantes por curso")
                                print("8. Ver profesores registrados ")
                                print("9. Ver informe de ganadores y perdedores ")
                                print("10. Desbloquear")
                                print("0. salir")
                                opc_coor = int(input("¬ "))
                                if opc_coor in [1,2,3,4,5,6,7,8,9,10,0]:
                                    break
                            except ValueError:
                                print("Ingrese número válido.")
                        # 1 validar estudiantes (documentos)
                        if opc_coor == 1:
                            while True:
                                try:
                                    cantidad = int(input("¿Cuántos documentos de estudiantes desea validar?: "))
                                    break
                                except ValueError:
                                    print("Ingrese un número.")
                            for i in range(cantidad):
                                while True:
                                    doc = input(f"Ingrese documento estudiante {i+1} (6-10 dígitos): ").strip()
                                    if re.fullmatch(r"\d{6,10}", doc):
                                        if doc in lista_estu or doc in lista_profe:
                                            print("Documento ya ingresado.")
                                        else:
                                            lista_estu.append(doc)
                                            print("Documento agregado.")
                                            break
                                    else:
                                        print("Formato inválido.")
                        # 2 validar profesores (documentos)
                        if opc_coor == 2:
                            while True:
                                try:
                                    cantidad = int(input("¿Cuántos documentos de profesores desea validar?: "))
                                    break
                                except ValueError:
                                    print("Ingrese un número.")
                            for i in range(cantidad):
                                while True:
                                    doc = input(f"Ingrese documento profesor {i+1} (6-10 dígitos): ").strip()
                                    if re.fullmatch(r"\d{6,10}", doc):
                                        if doc in lista_profe or doc in lista_estu:
                                            print("Documento ya ingresado.")
                                        else:
                                            lista_profe.append(doc)
                                            print("Documento agregado.")
                                            break
                                    else:
                                        print("Formato inválido.")
                        # 3 ver lista estudiantes validados
                        if opc_coor == 3:
                            print("\nDocumentos validados estudiantes:")
                            if len(lista_estu) == 0:
                                print("Ninguno.")
                            else:
                                for d in lista_estu:
                                    print("-", d)
                        # 4 ver mensajes
                        if opc_coor == 4:
                            while True:
                                print("\nMensajes recibidos:")
                                print("A. para ver mensajes de profesor.")
                                print("B. para ver mensajes de estudiante.")
                                me=input("Eliga A ó B: ").lower()
                                if me=="a" or me=="b":
                                    break
                                else:
                                    print("Error: eliga una de las opciones")
                            if me == "a":
                               if len(mensajes_cor_profe) == 0:
                                    print("No hay mensajes.")
                               else:
                                   for m in mensajes_cor_profe:
                                     print("¬", m)
                                   while True:
                                       try:
                                           d=int(input("Desea validar el o los documentos (1) SI ó (2) NO"))
                                           if d in [1, 2]:
                                                break
                                       except:
                                           print("Error: eliga una de las opciones")
                                   if d==1:
                                       lista_profe.extend(mensajes_cor_profe)
                                       print("Se validaron estos documentos")
                                   else:
                                        print("Estos documentos singen sin validar")
                            if me == "b":
                                    if len(mensajes_cor_estu) == 0:
                                        print("No hay mensajes.")
                                    else:
                                       for m in mensajes_cor_estu:
                                         print("¬", m)
                                       while True:
                                           try:
                                               d=int(input("Desea validar el o los documentos (1) SI ó (2) NO"))
                                               if d in [1, 2]:
                                                    break
                                           except:
                                               print("Error: eliga una de las opciones")
                                       if d==1:
                                           lista_estu.extend(mensajes_cor_estu)
                                           print("Se validaron estos documentos")
                                       else:
                                            print("Estos documentos singen sin validar")
                            
                        # 5 asignar materias a profesores (por usuario)
                        if opc_coor == 5:
                            nue=1
                            while nue == 1:
                                if len(lista_usuarios_profe) == 0:
                                    print("No hay usuarios de profesores registrados.")
                                else:
                                    print("\nUsuarios de profesores disponibles:")
                                    for i, u in enumerate(lista_usuarios_profe):
                                        print(f"{i+1}. {u}")
                                    while True:
                                        sel = input("Elija por número el usuario para asignarle materia: ").strip()
                                        if sel.isdigit():
                                            idx = int(sel)-1
                                            if 0 <= idx < len(lista_usuarios_profe):
                                                break
                                        print("Opción inválida.")
                                    usu_sel = lista_usuarios_profe[idx]
                                    print("\nMaterias disponibles:")
                                    for i, m in enumerate(materias):
                                        print(f"{i+1}. {m}")
                                    while True:
                                        selm = input("Elija materia por número: ").strip()
                                        if selm.isdigit():
                                            im = int(selm)-1
                                            if 0 <= im < len(materias):
                                                break
                                        print("Opción inválida.")
                                    materia_asig = materias[im]
                                    # actualizar profesores_data donde coincida el usuario
                                    actualizado = False
                                    for p in profesores_data:
                                        if p[0] == usu_sel:
                                            p[3] = materia_asig
                                            actualizado = True
                                    if actualizado:
                                        print("Materia asignada en registros.")
                                    else:
                                        print("Usuario no tiene registro completo. (puede registrarse primero)")
                                while True:
                                    try:
                                        nue=int(input("Desea realizar otra asignacion (1) SI ó (2) NO: "))
                                        if nue in [1, 2]:
                                            break
                                    except:
                                        print("Error: eliga 1 ó 2")
                                
                            
                        # 6 gestionar asignaciones profesor-curso (menu con 3 opciones)
                        if opc_coor == 6:
                            ini = 1
                            while ini == 1:
                                print("\n---------- GESTIÓN DE ASIGNACIONES ----------")
                                print("1. Asignar profesor a curso")
                                print("2. Actualizar asignación de profesor")
                                print("3. Eliminar asignación de profesor")
                                print("4. Volver")
                                op_asig = input("Elige una opción: ").strip()
                                if op_asig not in ["1","2","3","4"]:
                                    print("Opción inválida.")
                                    continue
                                if op_asig == "4":
                                    break
                                # ASIGNAR
                                if op_asig == "1":
                                    if len(profesores_data) == 0:
                                        print("No hay profesores registrados.")
                                    else:
                                        print("\nProfesores registrados:")
                                        for i, p in enumerate(profesores_data):
                                            print(f" {i+1}. Nombre: {p[2]} - Usuario: {p[0]} - Materia: {p[3]}")
                                        while True:
                                            sel = input("Elija profesor por número: ").strip()
                                            if sel.isdigit():
                                                idxp = int(sel)-1
                                                if 0 <= idxp < len(profesores_data):
                                                    break
                                            print("Opción inválida.")
                                        nombre_prof = profesores_data[idxp][2]
                                        print("\nCursos disponibles:")
                                        for i, c in enumerate(nombres_cursos):
                                            print(f"{i+1}. {c}")
                                        while True:
                                            selc = input("Elija curso por número: ").strip()
                                            if selc.isdigit():
                                                idxc = int(selc)-1
                                                if 0 <= idxc < len(todos_los_cursos):
                                                    break
                                            print("Opción inválida.")
                                        # limpiar asignación antigua del profesor
                                        for i in range(len(todos_los_cursos)):
                                            if len(todos_los_cursos[i])>0 and todos_los_cursos[i][0][0] == nombre_prof:
                                                todos_los_cursos[i].clear()
                                        # asignar nuevo
                                        todos_los_cursos[idxc].clear()
                                        todos_los_cursos[idxc].append([nombre_prof, profesores_data[idxp][3]])
                                        profesores_data[idxp][4] = nombres_cursos[idxc]
                                        print(f"Asignado {nombre_prof} a {nombres_cursos[idxc]}.")
                                # ACTUALIZAR
                                if op_asig == "2":
                                    if len(profesores_data) == 0:
                                        print("No hay profesores registrados.")
                                    else:
                                        print("\nProfesores registrados:")
                                        for i, p in enumerate(profesores_data):
                                            print(f"{i+1}. Nombre: {p[2]} - Curso: {p[4]}")
                                        while True:
                                            sel = input("Elija profesor por número: ").strip()
                                            if sel.isdigit():
                                                idxp = int(sel)-1
                                                if 0 <= idxp < len(profesores_data):
                                                    break
                                            print("Opción inválida.")
                                        nombre_prof = profesores_data[idxp][2]
                                        print("\nCursos disponibles:")
                                        for i, c in enumerate(nombres_cursos):
                                            print(f"{i+1}. {c}")
                                        while True:
                                            selc = input("Elija nuevo curso por número: ").strip()
                                            if selc.isdigit():
                                                idxc = int(selc)-1
                                                if 0 <= idxc < len(todos_los_cursos):
                                                    break
                                            print("Opción inválida.")
                                        # limpiar anterior
                                        for i in range(len(todos_los_cursos)):
                                            if len(todos_los_cursos[i])>0 and todos_los_cursos[i][0][0] == nombre_prof:
                                                todos_los_cursos[i].clear()
                                        # asignar nuevo
                                        todos_los_cursos[idxc].clear()
                                        todos_los_cursos[idxc].append([nombre_prof, profesores_data[idxp][3]])
                                        profesores_data[idxp][4] = nombres_cursos[idxc]
                                        print(f"Actualizado: {nombre_prof} ahora en {nombres_cursos[idxc]}.")
                                # ELIMINAR
                                if op_asig == "3":
                                    if len(profesores_data) == 0:
                                        print("No hay profesores registrados.")
                                    else:
                                        print("\nProfesores registrados:")
                                        for i, p in enumerate(profesores_data):
                                            print(f"{i+1}. Nombre: {p[2]} - Curso: {p[4]}")
                                        while True:
                                            sel = input("Elija profesor por número para eliminar asignación: ").strip()
                                            if sel.isdigit():
                                                idxp = int(sel)-1
                                                if 0 <= idxp < len(profesores_data):
                                                    break
                                            print("Opción inválida.")
                                        curso_actual = profesores_data[idxp][4]
                                        if curso_actual == "":
                                            print("Este profesor no tiene curso asignado.")
                                        else:
                                            pos = nombres_cursos.index(curso_actual)
                                            todos_los_cursos[pos].clear()
                                            profesores_data[idxp][4] = ""
                                            print("Asignación eliminada.")
                                # volver o seguir
                                while True:
                                    try:
                                        opv = int(input("Desea volver al menu de asignaciones? 1) SI 2) NO: "))
                                        if opv in [1,2]:
                                            break
                                    except ValueError:
                                        print("Ingrese 1 o 2.")
                                if opv == 2:
                                    ini = 0
                        # 7 gestionar estudiantes por curso (asignar/mover/eliminar)
                        if opc_coor == 7:
                            ent = 1
                            while ent == 1:
                                print("\n--- GESTION ESTUDIANTES POR CURSO ---")
                                print("1. Asignar estudiante a curso")
                                print("2. Mover estudiante entre cursos")
                                print("3. Eliminar estudiante de curso")
                                print("4. Volver")
                                selm = input("Elija opción: ").strip()
                                if selm not in ["1","2","3","4"]:
                                    print("Opción inválida.")
                                    continue
                                if selm == "4":
                                    break
                                # asignar
                                if selm == "1":
                                    if len(lista_usuarios_estu) == 0:
                                        print("No hay estudiantes registrados (usuarios).")
                                    else:
                                        print("\nEstudiantes (usuarios):")
                                        for i, u in enumerate(lista_usuarios_estu):
                                            print(f"{i+1}. {u}")
                                        while True:
                                            selu = input("Elija estudiante por número: ").strip()
                                            if selu.isdigit():
                                                idxu = int(selu)-1
                                                if 0 <= idxu < len(lista_usuarios_estu):
                                                    break
                                            print("Opción inválida.")
                                        usu_est = lista_usuarios_estu[idxu]
                                        print("\nCursos:")
                                        for i, c in enumerate(nombres_cursos):
                                            print(f"{i+1}. {c}")
                                        while True:
                                            selc = input("Elija curso por número: ").strip()
                                            if selc.isdigit():
                                                idxc = int(selc)-1
                                                if 0 <= idxc < len(estudiantes_por_curso):
                                                    break
                                            print("Opción inválida.")
                                        # comprobar si ya está en algún curso
                                        repetido = False
                                        for i in range(6):
                                            if usu_est in estudiantes_por_curso[i]:
                                                repetido = True
                                                print(f"El estudiante ya está en {nombres_cursos[i]}.")
                                        if not repetido:
                                            estudiantes_por_curso[idxc].append(usu_est)
                                            notas_por_curso[idxc].append([[] for _ in materias])
                                            solicitudes_habilitacion[idxc].append(["" for _ in materias])
                                            print(f"Asignado {usu_est} a {nombres_cursos[idxc]}.")

                                # mover
                                if selm == "2":
                                    if len(lista_usuarios_estu) == 0:
                                        print("No hay estudiantes registrados.")
                                    else:
                                        print("\nEstudiantes (usuarios):")
                                        for i, u in enumerate(lista_usuarios_estu):
                                            print(f"{i+1}. {u}")
                                        while True:
                                            selu = input("Elija estudiante por número: ").strip()
                                            if selu.isdigit():
                                                idxu = int(selu)-1
                                                if 0 <= idxu < len(lista_usuarios_estu):
                                                    break
                                            print("Opción inválida.")
                                        usu_est = lista_usuarios_estu[idxu]
                                        # localizar
                                        encontrado = False
                                        curso_actual = -1
                                        pos_est = -1
                                        for i in range(6):
                                            if usu_est in estudiantes_por_curso[i]:
                                                encontrado = True
                                                curso_actual = i
                                                pos_est = estudiantes_por_curso[i].index(usu_est)
                                                break
                                        if not encontrado:
                                            print("El estudiante no está en ningún curso.")
                                        else:
                                            print(f"Está en {nombres_cursos[curso_actual]}.")
                                            print("Seleccione nuevo curso:")
                                            for i, c in enumerate(nombres_cursos):
                                                print(f"{i+1}. {c}")
                                            while True:
                                                selc = input("Elija curso por número: ").strip()
                                                if selc.isdigit():
                                                    idxc = int(selc)-1
                                                    if 0 <= idxc < 6:
                                                        break
                                                print("Opción inválida.")
                                            if idxc == curso_actual:
                                                print("Ya está en ese curso.")
                                            else:
                                                estudiantes_por_curso[curso_actual].pop(pos_est)
                                                notas_por_curso[curso_actual].pop(pos_est)
                                                estudiantes_por_curso[idxc].append(usu_est)
                                                notas_por_curso[idxc].append([[] for _ in materias])
                                                solicitudes_habilitacion[idxc].append(["" for _ in materias])
                                                print("Movido correctamente.")
                                # eliminar
                                if selm == "3":
                                    if len(lista_usuarios_estu) == 0:
                                        print("No hay estudiantes registrados.")
                                    else:
                                        print("\nEstudiantes (usuarios):")
                                        for i, u in enumerate(lista_usuarios_estu):
                                            print(f"{i+1}. {u}")
                                        while True:
                                            selu = input("Elija estudiante por número: ").strip()
                                            if selu.isdigit():
                                                idxu = int(selu)-1
                                                if 0 <= idxu < len(lista_usuarios_estu):
                                                    break
                                            print("Opción inválida.")
                                        usu_est = lista_usuarios_estu[idxu]
                                        eliminado = False
                                        for i in range(6):
                                            if usu_est in estudiantes_por_curso[i]:
                                                p = estudiantes_por_curso[i].index(usu_est)
                                                estudiantes_por_curso[i].pop(p)
                                                notas_por_curso[i].pop(p)
                                                solicitudes_habilitacion[i].pop(p)
                                                eliminado = True
                                                print(f"El estudiante fue eliminado de {nombres_cursos[i]}.")
                                                break
                                        if not eliminado:
                                            print("No estaba asignado a ningún curso.")
                                # volver o seguir
                                while True:
                                    try:
                                        opv = int(input("Desea volver al menu gestión estudiantes? 1) SI 2) NO: "))
                                        if opv in [1,2]:
                                            break
                                    except ValueError:
                                        print("Ingrese 1 o 2.")
                                if opv == 2:
                                    ent = 0
                        # 8 ver profesores registrados
                        if opc_coor == 8:
                            print("\nProfesores registrados:")
                            if len(profesores_data) == 0:
                                print("Ninguno.")
                            else:
                                for p in profesores_data:
                                    print(f"- Nombre: {p[2]} - Usuario: {p[0]} - Materia: {p[3]} - Curso: {p[4]}")
                        #ver perdidos y ganados
                        if opc_coor == 9:
                            volver = 1
                            while volver ==1:
                                while True:
                                    print("\n......... OPCIONES........")
                                    print("A. para ver informe de ganadores")
                                    print("B. para ver informe de perdedores")
                                    elige= input("¬").lower()
                                    if elige =="a" or elige =="b":
                                        break
                                    else:
                                        print("Error: ingrese una de las opciones")
                                if len(ganaron) == 0 or len(perdieron) == 0:
                                    print("no hay promedio de estudiantes esperar notas del profesor") 
                                elif elige == "a":
                                    print("\n ------ Ganaron el año: -------")
                                    for gana in range(len(ganaron)):     
                                        print(gana[gana+1])
                                elif elige =="b":
                                    print("\n----- Perdieron el año -----")
                                    for perdio in range(len(perdieron)):      
                                        print(perdio[perdio+1])
                                while True:
                                    try:
                                        volver=int(input("Volver al menu de opciones de informe (1) SI o (2) NO: "))
                                        if volver in [1, 2]:
                                            break
                                    except:
                                        print("Error: eliga 1 o 2")
                        if opc_coor == 10:
                            if len(bloqueados) == 0:
                                print("No hay usuarios bloqueados")
                            else:
                                print("\nUsuarios bloqueados:")
                                for usuario in bloqueados:
                                    print(f"Usuario: {usuario[0]} - Documento: {usuario[1]}")
                                while True:
                                    try:
                                        cc=int(input("Desea desbloquear estos usuarios (1) SI ó (2) NO: "))
                                        if cc in [1,2]:
                                               break
                                    except:
                                        print("Error: eliga 1 ó 2")
                                if cc == 1:
                                       intentos_e = 0
                                       intentos_p = 0
                                       bloqueados.clear()
                                       print("usuarios desbloqueados correctamente")
                                else:
                                    print("Los usuarios sigen bloqueados")

                        # 0 salir
                        if opc_coor == 0:
                            print("Saliendo del menu del coordinador")
                            break
                    break
                else:
                    intentos_cor += 1
                    print("Usuario o contraseña coordinador incorrectos.")
                    if intentos_cor >= 3:
                        print("Intente mas tarde.")
                        break

        # ----------------- PROFESOR -----------------
        if tipo == 2:
            print("\n--- Inicio sesión Profesor ---")
            while True:
                nom = input("Ingrese su nombre (solo letras): ").strip()
                if re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúñÑ ]{2,}", nom):
                    print("Nombre válido.")
                    break
                else:
                    print("El nombre solo debe contener letras.")
            intentos_p = 0
            while True:
                usu_p = input(f"{nom} Ingrese su usuario: ").strip()
                if any(usu_p == b[0] for b in bloqueados):
                    print("El usuario está bloqueado.")
                    break
                cont_p = input(f"{nom} Ingrese su contraseña: ").strip()
                acceso = False
                registro_prof = None
                # buscar en profesores_data
                for p in profesores_data:
                    if p[0] == usu_p and p[1] == cont_p:
                        acceso = True
                        registro_prof = p
                        break
                if not acceso:
                    if usu_p in lista_usuarios_profe and cont_p in lista_contra_profe:
                        acceso = True
                        registro_prof = None
                if acceso:
                    print("Acceso concedido.")
                    if registro_prof is None:
                        print("Error: no tienes registro completo. Contacta al coordinador.")
                        break
                    else:
                        curso_prof = registro_prof[4]  # curso asignado al profesor
                        materia_prof = registro_prof[3]  # materia asignada
                        if curso_prof == "" or materia_prof == "":
                            print("No tienes curso o materia asignados. Contacta al coordinador.")
                            break
                        else:
                            pos_curso = nombres_cursos.index(curso_prof)
                            pos_materia = materias.index(materia_prof)
                            while True:
                                    while True:
                                        try:
                                            # ================= MENÚ PROFESOR =================
                                            print("\n===== MENÚ PROFESOR =====")
                                            print("1. Ver estudiantes del curso")
                                            print("2. Asignar / Editar notas")
                                            print("3. Ver solicitudes de habilitación")
                                            print("4. Salir")               
                                            op_profe = int(input("Seleccione opción: "))
                                            if op_profe in [1, 2, 3, 4]:
                                                break
                                        except ValueError:
                                            print("Error: elige una de las opciones")

                                    # ================= 1. VER ESTUDIANTES =================
                                    if op_profe == 1:
                                        if len(estudiantes_por_curso[pos_curso]) == 0:
                                            print("No hay estudiantes en tu curso.")
                                        else:
                                            print(f"\nEstudiantes en {curso_prof}:")
                                            for i, est in enumerate(estudiantes_por_curso[pos_curso]):
                                                print(f"{i+1}. {est}")

                                    # ================= 2. ASIGNAR NOTAS ====================
                                    elif op_profe == 2:
                                        if len(estudiantes_por_curso[pos_curso]) == 0:
                                            print("No hay estudiantes en tu curso.")
                                            continue
                                        print("\nEstudiantes disponibles:")
                                        for i, est in enumerate(estudiantes_por_curso[pos_curso]):
                                            print(f"{i+1}. {est}")
                                        # Selección del estudiante
                                        while True:
                                            sel = input("Seleccione estudiante por número: ").strip()
                                            if sel.isdigit():
                                                idx_est = int(sel)-1
                                                if 0 <= idx_est < len(estudiantes_por_curso[pos_curso]):
                                                    break
                                            print("Número inválido.")           
                                        if notas_por_curso[pos_curso][idx_est] == []:
                                            notas_por_curso[pos_curso][idx_est] = [[] for _ in materias]
                                        print(f"\nAsignando notas para {estudiantes_por_curso[pos_curso][idx_est]} en {materia_prof}:")
                                        nuevas_notas = []
                                        for n in range(1, 4):
                                            while True:
                                                try:
                                                    nota = float(input(f"Nota {n} (1-10): "))
                                                    if 1 <= nota <= 10:
                                                        nuevas_notas.append(nota)
                                                        break
                                                    else:
                                                        print("La nota debe estar entre 1 y 10.")
                                                except ValueError:
                                                    print("Ingrese un número válido.")
                                        # Guardar notas
                                        notas_por_curso[pos_curso][idx_est][pos_materia] = nuevas_notas
                                        prom = sum(nuevas_notas) / 3
                                        estado = "APROBADO" if prom >= 7 else "REPROBADO"
                                        print(f"Notas guardadas. Promedio: {prom:.2f} → {estado}")  

                                    # ================= 3. SOLICITUDES DE HABILITACIÓN ==============
                                    elif op_profe == 3:
                                        print("\n=== SOLICITUDES DE HABILITACIÓN ===")
                                        solicitudes = []
                                        # --- Validación: solicitudes inicializadas ---
                                        for i in range(len(estudiantes_por_curso[pos_curso])):
                                            if solicitudes_habilitacion[pos_curso][i] == []:
                                                solicitudes_habilitacion[pos_curso][i] = ["" for _ in materias]
                                        for i, est in enumerate(estudiantes_por_curso[pos_curso]):
                                            mensaje = solicitudes_habilitacion[pos_curso][i][pos_materia]
                                            if mensaje != "" and mensaje != "HABILITADO":
                                                solicitudes.append((i, est, mensaje))
                                        if len(solicitudes) == 0:
                                            print("No hay solicitudes pendientes para tu materia.")
                                            continue
                                        print("\nSolicitudes pendientes:")
                                        for n, (idx_est, nombre_est, mensaje) in enumerate(solicitudes, start=1):
                                            print(f"{n}. {nombre_est} → {mensaje}")
                                        # Elegir solicitud
                                        while True:
                                            sel = input("Seleccione número para habilitar o '0' para cancelar: ").strip()
                                            if sel.isdigit():
                                                sel = int(sel)
                                                if sel == 0:
                                                    print("Regresando...")
                                                    break
                                                if 1 <= sel <= len(solicitudes):
                                                    break
                                            print("Opción inválida.")
                                        if sel != 0:
                                            # Marcar como habilitado
                                            solicitudes_habilitacion[pos_curso][idx_est][pos_materia] = "HABILITADO"
                                            # Cambiar la nota a aprobada (promedio 7)
                                            notas_por_curso[pos_curso][idx_est][pos_materia] = [7.0, 7.0, 7.0]
                                            print(f"El estudiante {nombre_est} ha sido habilitado y aprobado en {materia_prof}.")

                                    # ================= 4. SALIR ========================
                                    elif op_profe == 4:
                                        print("Saliendo del menú del profesor....")
                                        break
                        break
                else:
                    intentos_p += 1
                    print("Usuario o contraseña incorrectos.")
                    if intentos_p >= 3:
                        print("Usuario bloqueado temporalmente .")
                        print("---- Datos para desbloquear ----")
                        while True:
                            doc_blo_pro = input("Ingrese número de documento: ").strip()
                            if not re.fullmatch(r"\d{6,10}", doc_blo_pro):
                                print("Error: el documento debe contener entre 6 y 10 dígitos.")
                                continue  
                            blo_usu_p = input("Ingrese su usuario: ").strip()
                            if blo_usu_p == "":
                                print("El nombre de usuario no puede estar vacío.")
                                continue
                            mensaje_blo_profe = [blo_usu_p, doc_blo_pro]
                            bloqueados.append(mensaje_blo_profe)
                            print("Mensaje enviado correctamente.")
                            break
                        break

        # ----------------- ESTUDIANTE -----------------
        if tipo == 3:
            print("\n--- Inicio sesión Estudiante ---")
            while True:
                nom_est = input("Ingrese su nombre (solo letras): ").strip()
                if re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúñÑ ]{2,}", nom_est):
                    print("Nombre válido.")
                    break
                else:
                    print("El nombre solo debe contener letras.")
            intentos_e = 0
            while True:
                usu_e = input(f"{nom_est} Ingrese su usuario: ").strip()
                if any(usu_e == b[0] for b in bloqueados):
                    print("El usuario está bloqueado.")
                    break
                cont_e = input(f"{nom_est} Ingrese su contraseña: ").strip()
                if usu_e in lista_usuarios_estu and cont_e in lista_contra_estu and lista_usuarios_estu.index(usu_e) == lista_contra_estu.index(cont_e):
                    print("Acceso correcto.")
                    # mostrar cursos del estudiante y notas
                    asignados = []
                    for i in range(6):
                        if usu_e in estudiantes_por_curso[i]:
                            asignados.append(nombres_cursos[i])
                    if len(asignados) == 0:
                        print("No estás asignado a ningún curso.")
                        break
                    else:
                        print("Estás en:", ", ".join(asignados))       
                        # Si el estudiante solo tiene un curso
                        curso_est = asignados[0]  
                        pos_curso = nombres_cursos.index(curso_est)
                        # Usamos el usuario (usu_e), no el documento
                        if usu_e in estudiantes_por_curso[pos_curso]:
                            pos_est = estudiantes_por_curso[pos_curso].index(usu_e)
                            
                        else:
                            print("No se encontró el usuario en el curso asignado.")
                        while True:
                                while True:
                                    print("\n===== MENÚ ESTUDIANTE =====")
                                    print("1. Ver notas")
                                    print("2. Ver promedio")
                                    print("3. Estado por materia")
                                    print("4. Solicitar habilitación")
                                    print("5. Salir")
                                    op_est = input("Seleccione: ")
                                    if op_est in ["1", "2", "3", "4", "5"]:
                                        break
                                    else:
                                        print("Error: eliga una de las opciones")
                                # Ver notas
                                if op_est == "1":
                                    for i, mat in enumerate(materias):
                                        notas = notas_por_curso[pos_curso][pos_est][i]
                                        if notas:
                                            # convierte la lista en texto separado por espacios
                                            notas_str = " ".join(str(n) for n in notas)
                                            print(f"{mat}: {notas_str} → {sum(notas)/3:.2f}")
                                        else:
                                            print(f"{mat}: sin notas")

                                # Promedio general
                                elif op_est == "2":
                                    total = 0
                                    cnt = 0
                                    for notas in notas_por_curso[pos_curso][pos_est]:
                                        if notas:
                                            total += sum(notas)/3
                                            cnt += 1
                                            año=total/cnt
                                    if cnt == 0:
                                        print("Sin notas.")
                                    else:
                                        print(f"Promedio general: {total/cnt:.2f}")
                                        if año >= 7:
                                            print("Felicidades gano el año ❤")
                                            ganaron.append(usu_e)
                                            
                                        elif año < 7:
                                            print("Esforzarse mas la proxima perdio el año ")
                                            perdieron.append(usu_e)
                                            
                                # Estado por materia
                                elif op_est == "3":
                                    for i, mat in enumerate(materias):
                                        notas = notas_por_curso[pos_curso][pos_est][i]
                                        if notas:
                                            prom = sum(notas)/3
                                            est = "APROBADO" if prom >= 7 else "REPROBADO"
                                            print(f"{mat}: {prom:.2f} → {est}")
                                        else:
                                            print(f"{mat}: sin notas")
                                # Solicitar habilitación
                                elif op_est == "4":
                                    print("\nMaterias:")
                                    for i, mat in enumerate(materias):
                                        print(f"{i+1}. {mat}")
                                    while True:
                                        m = input("Seleccione materia: ")
                                        if m.isdigit() and 1 <= int(m) <= len(materias):
                                            pos_mat = int(m)-1
                                            break
                                    if solicitudes_habilitacion[pos_curso][pos_est][pos_mat] != "":
                                        print("Ya existe una solicitud o ya estás habilitado.")
                                        continue
                                    msg = input("Motivo de solicitud: ")
                                    solicitudes_habilitacion[pos_curso][pos_est][pos_mat] = msg
                                    print("Solicitud enviada.")
                                # Salir
                                elif op_est == "5":
                                    print("Saliendo del meu del estudiante")
                                    break
                        break
                else:
                    intentos_e += 1
                    print("Usuario o contraseña incorrectos.")
                    if intentos_e >= 3:
                        print("Usuario bloqueado temporalmente .")
                        print("---- Datos para desbloquear ----")
                        while True:
                            doc_blo_est = input("Ingrese número de documento: ").strip()
                            if not re.fullmatch(r"\d{6,10}", doc_blo_est):
                                print("Error: el documento debe contener entre 6 y 10 dígitos.")
                                continue  
                            blo_usu_e = input("Ingrese su usuario: ").strip()
                            if blo_usu_e == "":
                                print("El nombre de usuario no puede estar vacío.")
                                continue
                            mensaje_blo_est = [blo_usu_e, doc_blo_est]
                            bloqueados.append(mensaje_blo_est)
                            print("Mensaje enviado correctamente.")
                            break
                        break


          
