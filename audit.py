import re

#ruta relativa del archivo de logs que vamos a auditar
LOG_FILE = "test_logs/auth_sample.log"

#Bloque que utilizo para validar IPs
IP_OCTET = r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)"

#Patron para extraer IP o usuario en intentos fallidos de SSH (con invalid user opcional)
FAILED_PATTERN = re.compile(rf"Failed password for (?:invalid user )?(?P<user>\S+) from (?P<ip>{IP_OCTET}\.{IP_OCTET}\.{IP_OCTET}\.{IP_OCTET})")


#Funcion para leer los logs
#Uso file_path asi puedo reutilizar el script si deseo cambiar el archivo de logs a leer
def read_logs(file_path):
    """Lee el archivo de logs linea por linea, eliminando comentarios"""
    #Abrimos file_path en modo solo lectura, nos aseguramos que lea bien los
    #caracteres especiales con enconding y guardamos en la variable f.
    with open(file_path,"r",encoding="utf-8") as f:
        #Para evitar colapsos de la RAM, utilizamos el siguiente for que procesa linea por linea
        for line in f:
            line = line.strip() #Limpiamos line(los \n o espacios sobrantes)
            #Si no hay linea o es un comentario continuamos la ejecución
            if not line or line.startswith("#"):
                continue
            
            #Aplicamos la expresión regular sobre la linea actual, si encuentra aceptado
            #devuelve none, si no devuelve un objeto march
            match = FAILED_PATTERN.search(line)
            
            if match:
                #Extraemos los valores ip y user
                ip = match.group("ip")
                user = match.group("user")
                print(f"[ERROR] IP:{ip} y USER: {user}")          
            
if __name__ == "__main__":
    read_logs(LOG_FILE)
    
        