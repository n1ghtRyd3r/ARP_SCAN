# Como trabajar con ficheros
# https://www.w3schools.com/python/python_file_handling.asp

from datetime import datetime
from scapy.all import srp, Ether, ARP, conf, get_if_list, get_if_addr
import netifaces

logo = """
 █████╗ ██████╗ ██████╗     ███████╗ ██████╗ █████╗ ███╗   ██╗
██╔══██╗██╔══██╗██╔══██╗    ██╔════╝██╔════╝██╔══██╗████╗  ██║
███████║██████╔╝██████╔╝    ███████╗██║     ███████║██╔██╗ ██║
██╔══██║██╔══██╗██╔═══╝     ╚════██║██║     ██╔══██║██║╚██╗██║
██║  ██║██║  ██║██║         ███████║╚██████╗██║  ██║██║ ╚████║
╚═╝  ╚═╝╚═╝  ╚═╝╚═╝         ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝
"""

def selectInterface():
    conf.verb = 0 # Silenciamos la verbosidad del programa
    str_interface = None # Creamos una varibale que almacenará la interfaz sobre la que realizar el escaneo ARP
    

    str_askInterface = str(input(f">> Trabajando sobre la interfaz [{conf.iface}], quieres cambiarla? (y, N): "))
    
    match str_askInterface:
        case "y" | "Y":
            print(f"Interfaces disponibles:")
            str_ifaces = get_if_list()

            for _ in range(len(str_ifaces)):
                print(f"[{_}] {str_ifaces[_]}")

            try:
                int_userSelectIface = int(input(">> Indica la interfaz a utilizar: "))
                if int_userSelectIface in range(len(str_ifaces)):
                    str_interface = str(str_ifaces[int_userSelectIface])
                    return str_interface
                else:
                    print("Interfaz seleccionada inexistente, introduce su número")
            except:
                print("Interfaz incorrecta, introduce su número")
                

        case "n" | "N" | "" :
            str_interface = str(conf.iface)
            return str_interface


def getCIDR(iface:str):
    
    try:
        str_UserLocalIp = get_if_addr(iface) # Obtenemos la ip local del usuario para pasarla junto a la netmask a ARP para creación automática de IP's de la red
        str_netmask = netifaces.ifaddresses(iface)[2][0]["netmask"] # Obtenemos el netmask de la interfaz
        str_cidr = "/"+str(sum([bin(int(x)).count('1') for x in str_netmask.split('.')])) # Pasamos la netmask a binario y sumamos los 1 para saber el CIDR que necesita ARP
        print(f"""
            Info disclosure:
              - Interface {iface}
              - Ip {str_UserLocalIp}
              - Netmask {str_netmask}
              - CIDR {str_cidr}
            """)
        return iface,str_UserLocalIp, str_cidr
    
    except:
        print("Error al seleccionar la netmask de tu interfaz")
        return False
    
def scanARP():

    print(logo)

    iface,str_UserLocalIp, str_cidr = getCIDR(selectInterface())
    
    try:
        print(f"Iniciando escaneo sobre la interfaz [{iface}] en la red [{str_UserLocalIp + str_cidr}]")
        int_start = datetime.now()

        wan, unwan = srp(Ether(dst="ff:ff:ff:ff:ff:ff")/ARP(pdst=str(str_UserLocalIp+str_cidr)),
                        iface=iface,
                        timeout = 2,
                        inter = 0.2)

        for send,recv in wan:
            str_output = str(recv.sprintf(r"%ARP.psrc% - %Ether.src%"))
            print(f"[Found] {str_output}")
        int_end = datetime.now()

        print(f"Duration: {int_end - int_start}")
    except:
        print("Ha ocurrido un error en el escaneo")

if __name__ == "__main__":
    scanARP()
