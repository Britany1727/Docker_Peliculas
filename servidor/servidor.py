from xmlrpc.server import SimpleXMLRPCServer
from datetime import datetime

# Lista en memoria para almacenar las películas.
peliculas = [
]

def registrar_log(operacion, detalles):
    """Registra en la consola del servidor cada solicitud con un timestamp."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] Operación: {operacion} | Detalles: {detalles}")


def listar_peliculas():
    registrar_log("listar_peliculas", "Solicitud de lista completa")
    return peliculas

def consultar_pelicula(id):
    registrar_log("consultar_pelicula", f"Buscando ID: {id}")
    for p in peliculas:
        if p['id'] == str(id).strip():
            return p
    return f"Película con ID {id} no encontrada"


def registrar_pelicula(nombre, genero):
    if peliculas:
        nuevo_id = max(int(p['id']) for p in peliculas) + 1
    else:
        nuevo_id = 1
    
    id_asignado = str(nuevo_id)
    
    registrar_log("registrar_pelicula", f"ID Asignado: {id_asignado}, Nombre: {nombre}, Género: {genero}")
    
    nueva_pelicula = {
        'id': id_asignado,
        'nombre': nombre.strip(),
        'genero': genero.strip()
    }
    peliculas.append(nueva_pelicula)
    return f"Película registrada exitosamente"

def actualizar_pelicula(id, nombre, genero):
    registrar_log("actualizar_pelicula", f"Modificando ID: {id}")
    
    for p in peliculas:
        if p['id'] == str(id).strip():
            p['nombre'] = nombre.strip()
            p['genero'] = genero.strip()
            return f"Película con ID {id} actualizada exitosamente"
            
    return "Película no encontrada"

def eliminar_pelicula(id):
    registrar_log("eliminar_pelicula", f"Eliminando ID: {id}")
    
    for p in peliculas:
        if p['id'] == str(id).strip():
            peliculas.remove(p) 
            return f"Película con ID {id} eliminada exitosamente"
            
    return "Película no encontrada"


def main():
    # Escuchando en el puerto 9000
    server = SimpleXMLRPCServer(('0.0.0.0', 8000), allow_none=True)
    
    # Registro de todas las funciones RPC
    server.register_function(listar_peliculas, 'listar_peliculas')
    server.register_function(consultar_pelicula, 'consultar_pelicula')
    server.register_function(registrar_pelicula, 'registrar_pelicula')
    server.register_function(actualizar_pelicula, 'actualizar_pelicula')
    server.register_function(eliminar_pelicula, 'eliminar_pelicula')
    
    print('Servidor RPC escuchando en puerto 8000...')
    server.serve_forever()

if __name__ == '__main__':
    main()