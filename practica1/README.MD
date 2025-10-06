# Ejercicios Práctica 1

1. **Crear un entorno de trabajo**  
    Creamos un directorio donde se se construirá nuestro entorno de trabajo:
    ```mkdir -p /ros2_ws/src```

    Nos movemos al directorio ```cd ros2_ws``` e inicializamos el entorno de trabajo lanzando el comando
    ```colcon build```

    Nos aseguramos de que el source esté correctamente establecido con ```source /opt/ros/jazzy/setup.bash```

2. **Crear un ejemplo básico de publish/subscribe y compilar con colcon**  
    - **C++:** Implementa un nodo publicador y un nodo suscriptor en C++.  
    - **Python:** Implementa un nodo publicador y un nodo suscriptor en Python.  
    Compila ambos ejemplos usando `colcon build`.

3. **Revisar los ejemplos básicos de publish/subscribe en este repositorio**  
    Analiza los ejemplos existentes, compara las aproximaciones en C++ y Python, y enumera las diferencias a nivel de código (sintaxis, inicialización de nodos, manejo de mensajes, etc.).

4. **Enumera los parámetros necesarios en Colcon para compilar un solo paquete**  
    Ejemplo: `colcon build --packages-select <nombre_paquete>`

5. **¿Para qué sirve el parámetro `--symlink-install`? ¿Con qué lo utilizas?**  
    Explica que permite instalar enlaces simbólicos en vez de copiar archivos, facilitando el desarrollo.

6. **¿Para qué se utiliza el comando:**  
    `rosdep install --from-paths src -y --ignore-src`  
    Explica que instala las dependencias necesarias para los paquetes del workspace.

7. **Revisar y explicar las diferencias entre las carpetas:**  
    - `install`
    - `devel`
    - `build`
    - `src`
    - `srv`
    - `rosidl`
    - `log`  
    Describe la función de cada carpeta en el workspace de ROS 2.

8. **Explica el proceso para usar la cámara de tu PC con un componente ROS 2**  
    Ejemplo: [usb_cam](https://github.com/ros-drivers/usb_cam)  
    Describe cómo instalar el paquete, lanzar el nodo y visualizar la imagen.
