```Markdown
 █████╗ ██████╗ ██████╗     ███████╗ ██████╗ █████╗ ███╗   ██╗
██╔══██╗██╔══██╗██╔══██╗    ██╔════╝██╔════╝██╔══██╗████╗  ██║
███████║██████╔╝██████╔╝    ███████╗██║     ███████║██╔██╗ ██║
██╔══██║██╔══██╗██╔═══╝     ╚════██║██║     ██╔══██║██║╚██╗██║
██║  ██║██║  ██║██║         ███████║╚██████╗██║  ██║██║ ╚████║
╚═╝  ╚═╝╚═╝  ╚═╝╚═╝         ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝
```
# Info

Este programa escrito en python es un scanner ARP que trabaja sobre cualquier interfaz de red que tengas en tu equipo, ya sea virtual o física, permitiendo el escaneo de todo el rango de red dado. 

Si los pings entre usuarios de la red esta bloqueado, este programa puede ser de ayuda para descubrir posibles equipos conectados a la red y ver si están activos. 


# Implementación

Para poder ejecutar este programa se necesita permisos de **ADMINISTRADOR** sobre el equipo desde el que se ejecuta.

Las librerías utilizadas han sido: 

    - scapy
        - Creación de paquetes y envío de los mismos sobre la red

    - netifaces
        - Para la detección de interfaces de red 

## Uso

Para proceder, puedes utilizar el instalador adjunto o hacerlo manualmente. 

```shell
 $ python3 -m venv venv_arp

 $ source venv_arp/bin/activate

 $ pip install -r requirements.txt
```

Y, una vez preparado el entorno, lo ejecutamos como **root**

```shell
 # source venv_arp/bin/activate

 # python3 arp_scan.py
```



