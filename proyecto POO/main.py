import os
import threading
from videojuego import Videojuego
from inventario import Inventario
from database import Database
from empleado import Empleado
from gestor_pedidos import GestorPedidos

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def pausar():
     input("\nPresiona Enter para continuar...")

def mostrar_menu_principal():
    
    print("" + "="*50)
    print("       🎮 TIENDA DE VIDEOJUEGOS 🎮")
    print("="*50)
    print("1. 📋 Ver catálogo")
    print("2. ➕ Agregar videojuego")
    print("3. 🔍 Buscar videojuego por ID")
    print("4. ✏️ Actualizar precio")
    print("5. ❌ Eliminar videojuego")
    print("6. 🗺️ Ver matriz de inventario")
    print("7. 👥 Gestión de empleados")
    print("8. 📦 Tomar pedido (modo empleado)")
    print("9. 💰 Ver ventas realizadas")
    print("10. 💾 Guardar datos")
    print("11. 📂 Cargar datos")
    print("12. 🚪 Salir")
    print("="*50)
    print("/"*50)

def mostrar_menu_empleados(empleados):
   
    print("\n" + "="*40)
    print("        👥 SELECCIONAR EMPLEADO")
    print("="*40)
    for i, emp in enumerate(empleados):
        print(f"{i+1}. {emp.nombre} (ID: {emp.id_empleado})")
    print(f"{len(empleados)+1}. Crear nuevo empleado")
    print(f"{len(empleados)+2}. Volver al menú principal")
    print("-"*40)

def crear_empleado():
    
    print("\n--- CREAR NUEVO EMPLEADO ---")
    try:
        id_empleado = input("ID del empleado (solo números): ").strip()
        nombre = input("Nombre del empleado: ").strip()
        cargo = input("Cargo (Vendedor/Cajero/etc): ").strip()
        
        empleado = Empleado(id_empleado, nombre, cargo)
        print(f"✅ Empleado '{nombre}' creado exitosamente")
        return empleado
    except Exception as e:
        print(f"❌ Error al crear empleado: {e}")
        return None

def tomar_pedido(empleado, gestor_pedidos, inventario):
    
    print(f"\n--- TOMAR PEDIDO - Empleado: {empleado.nombre} ---")
    
    # Mostrar juegos disponibles
    print("\n🎮 JUEGOS DISPONIBLES:")
    for i in range(inventario.filas):
        for j in range(inventario.columnas):
            juego = inventario.matriz[i][j]
            if juego:
                print(f"   ID: {juego.get_id()} - {juego.get_nombre()} - ${juego.get_precio():.2f}")
    
    try:
        id_juego = input("\nID del juego que quiere el cliente: ").strip()
        cantidad = int(input("Cantidad de copias: "))
        
        # Verificar que el juego existe
        juego, _, _ = inventario.buscar_por_id(id_juego)
        if not juego:
            print(f"❌ El juego con ID {id_juego} no existe en el inventario")
            return
        
        # Tomar el pedido
        pedido = empleado.tomar_pedido(gestor_pedidos, id_juego, cantidad)
        print(f"\n✅ Pedido registrado correctamente")
        print(f"   ID Pedido: {pedido.id_pedido}")
        print(f"   Será procesado automáticamente en menos de {gestor_pedidos.intervalo} segundos")
        
    except ValueError:
        print("❌ Error: La cantidad debe ser un número válido")
    except Exception as e:
        print(f"❌ Error: {e}")

def gestion_empleados(empleados):
    #Menú de gestión de empleados
    print("\n--- GESTIÓN DE EMPLEADOS ---")
    if not empleados:
        print("📭 No hay empleados registrados")
    else:
        print("\n📋 LISTA DE EMPLEADOS:")
        for emp in empleados:
            emp.mostrar_info()
            print()
    
    print("1. Agregar nuevo empleado")
    print("2. Volver")
    
    opcion = input("Opción: ").strip()
    if opcion == "1":
        nuevo = crear_empleado()
        if nuevo:
            empleados.append(nuevo)

def main():
    # Inicializar el inventario y la base de datos
    inventario = Inventario(filas=5, columnas=5)
    db = Database()
    
    # Inicializar gestión de empleados y pedidos
    empleados = []
    gestor_pedidos = GestorPedidos(inventario, intervalo_segundos=60)  
    
    print("🔄 Cargando datos guardados...")
    db.cargar_inventario(inventario)
    
    # Iniciar el gestor de pedidos (procesamiento automático en segundo plano)
    gestor_pedidos.iniciar()
    
    # Crear un empleado por defecto 
    if not empleados:
        empleados.append(Empleado(1, "Admin", "Administrador"))
        print("👤 Empleado por defecto creado: Admin (ID: 1)")
    
    empleado_actual = None
    
    while True:
        mostrar_menu_principal()
        opcion = input("\nSelecciona una opción: ").strip()
        
        if opcion == "1":

            limpiar_pantalla()
            inventario.mostrar_catalogo()
            pausar()
        
        elif opcion == "2":
            limpiar_pantalla()
            from Main_2 import agregar_videojuego
            agregar_videojuego(inventario)
            pausar()
        
        elif opcion == "3":
            limpiar_pantalla()
            from Main_2 import buscar_videojuego
            buscar_videojuego(inventario)
            pausar()
        
        elif opcion == "4":
            limpiar_pantalla()
            from Main_2 import actualizar_precio
            actualizar_precio(inventario)
            pausar()
        
        elif opcion == "5":
            limpiar_pantalla()
            from Main_2 import eliminar_videojuego
            eliminar_videojuego(inventario)
            pausar()
        
        elif opcion == "6":
            limpiar_pantalla()
            inventario.mostrar_matriz()
            pausar()
        
        elif opcion == "7":
            limpiar_pantalla()
            gestion_empleados(empleados)
            pausar()
        
        elif opcion == "8":
            limpiar_pantalla()
            
            while True:
                mostrar_menu_empleados(empleados)
                sub_opcion = input("Opción: ").strip()
                
                try:
                    op_num = int(sub_opcion)
                    if 1 <= op_num <= len(empleados):
                        empleado_actual = empleados[op_num - 1]
                        break
                    elif op_num == len(empleados) + 1:
                        nuevo = crear_empleado()
                        if nuevo:
                            empleados.append(nuevo)
                            empleado_actual = nuevo
                            break
                    elif op_num == len(empleados) + 2:
                        empleado_actual = None
                        break
                    else:
                        print("❌ Opción inválida")
                except ValueError:
                    print("❌ Ingresa un número válido")
            
            if empleado_actual:
                tomar_pedido(empleado_actual, gestor_pedidos, inventario)
            pausar()
        
        elif opcion == "9":
            limpiar_pantalla()
            inventario.mostrar_ventas()
            pausar()
        
        elif opcion == "10":
            limpiar_pantalla()
            db.guardar_inventario(inventario)
           
            pausar()
        
        elif opcion == "11":
            limpiar_pantalla()
            db.cargar_inventario(inventario)
            pausar()
        
        elif opcion == "12":
            print("\n👋 ¡Gracias por usar la tienda de videojuegos!")
            print("💾 Guardando datos antes de salir...")
            gestor_pedidos.detener()
            db.guardar_inventario(inventario)
            break
        
        else:
            print("❌ Opción no válida")
            pausar()
        
        limpiar_pantalla()

if __name__ == "__main__":
    main()