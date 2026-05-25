import threading
import time
from pedido import Pedido

class GestorPedidos:
    def __init__(self, inventario, intervalo_segundos=60):
        
        self.cola_pedidos = []  
        self.pedidos_procesados = []  
        self.inventario = inventario
        self.intervalo = intervalo_segundos
        self.contador_pedidos = 0
        self.ejecutando = False
        self.hilo_procesador = None
        
        # Estadísticas
        self.total_pedidos = 0
        self.pedidos_exitosos = 0
        self.pedidos_fallidos = 0
    
    def agregar_pedido(self, pedido):
        """Un empleado agrega un pedido a la cola"""
        self.cola_pedidos.append(pedido)
        self.total_pedidos += 1
        self.contador_pedidos += 1
        print(f"✅ Pedido {pedido.id_pedido} agregado a la cola. Total pendientes: {len(self.cola_pedidos)}")
    
    def procesar_pedidos(self):
        """
        Procesa TODOS los pedidos pendientes
        Esto se ejecuta cada X segundos
        """
        if not self.cola_pedidos:
            return
        
        print(f"\n🔄 PROCESANDO {len(self.cola_pedidos)} PEDIDOS PENDIENTES...")
        
        pedidos_a_procesar = self.cola_pedidos.copy()  # Copia para no modificar mientras iteramos
        self.cola_pedidos = []  # Vaciar la cola original
        
        for pedido in pedidos_a_procesar:
            # Buscar el juego en el inventario
            juego, fila, columna = self.inventario.buscar_por_id(pedido.id_videojuego)
            
            if juego:
                # El juego existe, procesar el pedido
                # En una versión real, aquí se descontaría stock
                # Por ahora, solo registramos que se puede vender
                pedido.estado = "PROCESADO"
                self.pedidos_procesados.append(pedido)
                self.pedidos_exitosos += 1
                
                print(f"   ✅ Pedido {pedido.id_pedido}: Juego '{juego.get_nombre()}' disponible")
                
                # OPCIONAL: Registrar la venta en una matriz de ventas
                self.inventario.registrar_venta(
                    id_videojuego=pedido.id_videojuego,
                    cantidad=pedido.cantidad,
                    empleado=pedido.nombre_empleado
                )
            else:
                # El juego no existe
                pedido.estado = "ERROR"
                self.pedidos_procesados.append(pedido)
                self.pedidos_fallidos += 1
                print(f"   ❌ Pedido {pedido.id_pedido}: Juego ID {pedido.id_videojuego} NO encontrado")
        
        print(f"📊 Procesamiento completado. Éxitos: {self.pedidos_exitosos}, Fallidos: {self.pedidos_fallidos}\n")
    
    def bucle_procesador(self):
        """Bucle que se ejecuta en un hilo separado"""
        while self.ejecutando:
            time.sleep(self.intervalo)
            if self.ejecutando:  # Verificar de nuevo por si se detuvo durante el sleep
                self.procesar_pedidos()
    
    def iniciar(self):
        """Inicia el procesamiento automático de pedidos"""
        if not self.ejecutando:
            self.ejecutando = True
            self.hilo_procesador = threading.Thread(target=self.bucle_procesador, daemon=True)
            self.hilo_procesador.start()
            print(f"🚀 Gestor de pedidos iniciado. Procesando cada {self.intervalo} segundos")
    
    def detener(self):
        """Detiene el procesamiento automático"""
        self.ejecutando = False
        if self.hilo_procesador:
            self.hilo_procesador.join(timeout=2)
        print("🛑 Gestor de pedidos detenido")
    
    def mostrar_estadisticas(self):
        """Muestra estadísticas de pedidos"""
        print("\n" + "="*50)
        print("        📊 ESTADÍSTICAS DE PEDIDOS")
        print("="*50)
        print(f"Total pedidos recibidos: {self.total_pedidos}")
        print(f"Pedidos exitosos: {self.pedidos_exitosos}")
        print(f"Pedidos fallidos: {self.pedidos_fallidos}")
        print(f"Pedidos pendientes: {len(self.cola_pedidos)}")
        print(f"Intervalo de procesamiento: {self.intervalo} segundos")
        
        if self.pedidos_procesados:
            print("\n📋 Últimos 5 pedidos procesados:")
            for pedido in self.pedidos_procesados[-5:]:
                pedido.mostrar_resumen()