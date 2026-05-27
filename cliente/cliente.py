import xmlrpc.client
import time
import sys

def mostrar_menu():
    print("\n--- Menú ------")
    print("1. Ver lista de películas")
    print("2. Agregar una película")
    print("3. Actualizar una película")
    print("4. Eliminar una película")
    print("5. Salir")

def main():
    url_servidor = 'http://servidor:8000/'
    
    print("Conectando al servidor RPC...")
    time.sleep(1) 
    
    try:
        proxy = xmlrpc.client.ServerProxy(url_servidor)
    except Exception as e:
        print(f"Error al inicializar el proxy: {e}")
        sys.exit(1)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-5): ").strip()
        
        
        if opcion == '1':
            print("\n--- Lista de Películas ---")
            try:
                peliculas = proxy.listar_peliculas()
                if peliculas and isinstance(peliculas, list):
                    for p in peliculas:
                        print(f"ID: {p['id']} | Nombre: {p['nombre']} | Género: {p['genero']}")
                else:
                    print("No hay películas registradas o la respuesta no es válida.")
            except Exception as e:
                print(f"Error de comunicación: {e}")

        
        elif opcion == '2':
            print("\n--- Registrar Película ---")
            nombre = input("Nombre: ").strip()
            genero = input("Género: ").strip()

            try:
                respuesta = proxy.registrar_pelicula(nombre, genero)
                print(f"\nRespuesta del Servidor: {respuesta}")
            except Exception as e:
                print(f"Error al registrar: {e}")
                
        
        elif opcion == '3':
            print("\n--- Actualizar Película ---")
            id = input("Ingrese el ID de la película a actualizar: ").strip()
            
            try:
                # 1. Primero le pedimos al servidor los datos actuales de la película
                respuesta = proxy.consultar_pelicula(id)
                
                # 2. Si el servidor encuentra la película, nos devolverá un diccionario
                if isinstance(respuesta, dict):
                    print("\nDatos actuales de la película:")
                    print(f"  ID:      {respuesta['id']}")
                    print(f"  Nombre:  {respuesta['nombre']}")
                    print(f"  Género:  {respuesta['genero']}")
                    print("-" * 34)
                    
                    # 3. Solicitamos los nuevos datos al usuario
                    nuevo_nombre = input("Nuevo Nombre (dejar vacío para mantener): ").strip()
                    nuevo_genero = input("Nuevo Género (dejar vacío para mantener): ").strip()
                    
                    # 4. Si el usuario presiona Enter sin escribir, conservamos lo que ya estaba
                    nombre_final = nuevo_nombre if nuevo_nombre else respuesta['nombre']
                    genero_final = nuevo_genero if nuevo_genero else respuesta['genero']
                    
                    # 5. Enviamos los datos definitivos para actualizar en el servidor
                    rep_actualizacion = proxy.actualizar_pelicula(id, nombre_final, genero_final)
                    print(f"\nRespuesta del Servidor: {rep_actualizacion}")
                
                else:
                    # Si el servidor no la encuentra, "respuesta" será un texto (string) de error
                    print(f"\nRespuesta del Servidor: {respuesta}")
                    
            except Exception as e:
                print(f"Error al comunicar con el servidor: {e}")

        
        
        elif opcion == '4':
            print("\n--- Eliminar Película ---")
            id = input("Ingrese el ID de la película a eliminar: ").strip()
            
            # Confirmación de seguridad
            confirmar = input(f"¿Está seguro de eliminar la película con ID {id}? (s/n): ").strip().lower()
            if confirmar == 's':
                try:
                    respuesta = proxy.eliminar_pelicula(id)
                    print(f"\nRespuesta del Servidor: {respuesta}")
                except Exception as e:
                    print(f"Error al eliminar: {e}")
            else:
                print("Operación cancelada.")

        
        elif opcion == '5':
            print("\nSaliendo del sistema...")
            break
            
        else:
            print("\nOpción no válida. Intente de nuevo.")

if __name__ == '__main__':
    main()