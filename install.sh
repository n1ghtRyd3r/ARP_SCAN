#!/bin/bash

# Verificar la instalación de dos librerías necesarias para la compilación de las dependencias usadas.
# sudo apt install gcc python-dev-is-python3

python3 -m venv venv_arp 

source venv_arp/bin/activate

pip install -r requirements.txt
