# Este archivo contiene las funciones que estaban en main.py originalmente

from videojuego import Videojuego

def agregar_videojuego(inventario):
    """Función para agregar un nuevo videojuego"""
    print("\n--- AGREGAR NUEVO VIDEOJUEGO ---")
    
    try:
        id_input = input("ID del videojuego (solo números): ").strip()
        
        # Validar que sea número
        if not id_input.isdigit():
            print("❌ Error: El ID debe contener solo números")
            return
        
        # Verificar si el ID ya existe
        juego_existente, _, _ = inventario.buscar_por_id(id_input)
        if juego_existente:
            print("❌ Ya existe un videojuego con ese ID")
            return
        
        nombre = input("Nombre del videojuego: ").strip()
        precio = float(input("Precio del videojuego: $"))
        
        nuevo_juego = Videojuego(id_input, nombre, precio)
        inventario.agregar_juego(nuevo_juego)
        
    except ValueError:
        print("❌ Error: El precio debe ser un número válido")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")

def buscar_videojuego(inventario):
    """Función para buscar un videojuego por ID"""
    print("\n--- BUSCAR VIDEOJUEGO ---")
    id_input = input("Ingresa el ID del videojuego: ").strip()
    
    juego, fila, columna = inventario.buscar_por_id(id_input)
    
    if juego:
        print("\n✅ Videojuego encontrado:")
        print(f"   📍 Posición: Fila {fila}, Columna {columna}")
        juego.mostrar_info()
    else:
        print(f"❌ No se encontró un videojuego con ID: {id_input}")

def actualizar_precio(inventario):
    """Función para actualizar el precio de un videojuego"""
    print("\n--- ACTUALIZAR PRECIO ---")
    id_input = input("Ingresa el ID del videojuego: ").strip()
    
    juego, _, _ = inventario.buscar_por_id(id_input)
    
    if juego:
        print(f"Precio actual: ${juego.get_precio():.2f}")
        try:
            nuevo_precio = float(input("Nuevo precio: $"))
            inventario.actualizar_precio(id_input, nuevo_precio)
        except ValueError:
            print("❌ Error: El precio debe ser un número válido")
    else:
        print(f"❌ No se encontró un videojuego con ID: {id_input}")

def eliminar_videojuego(inventario):
    """Función para eliminar un videojuego"""
    print("\n--- ELIMINAR VIDEOJUEGO ---")
    id_input = input("Ingresa el ID del videojuego a eliminar: ").strip()
    
    juego, _, _ = inventario.buscar_por_id(id_input)
    if juego:
        print(f"\n⚠️ ¿Estás seguro de eliminar '{juego.get_nombre()}'?")
        confirmar = input("Escribe 'SI' para confirmar: ").strip().upper()
        
        if confirmar == "SI":
            inventario.eliminar_juego(id_input)
        else:
            print("❌ Eliminación cancelada")
    else:
        print(f"❌ No se encontró un videojuego con ID: {id_input}")