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

    A grandes rasgos: El código de python es más conciso y legible y no requiere declaración manual de tipos ni gestión manual de memoria, mientras que en C++ el código es bastante más extenso y requiere declarar los tipos de los objetos y hacer un manejo manual de la memoria.

    Más en profundidad:


    - **Inicialización de nodos**
        - **Python**
            ```python
            rclpy.init(args=args)
            rclpy.spin(node)
            ```
        - **C++**
            ```cpp
            rclcpp::init(argc, argv);
            rclcpp::spin(std::make_shared<MinimalPublisher>());
            ```

    - **Creación de publisher/subscriber**
        - **Python**
            ```python
            self.publisher_ = self.create_publisher(String, 'topic', 10)
            ```
        - **C++**
            ```cpp
            publisher_ = this->create_publisher<std_msgs::msg::String>("topic", 10);
            ```

    - **Manejo de mensajes**
        - **Python**
            ```python
            msg = String()
            msg.data = "mensaje"
            self.publisher_.publish(msg)
            ```
        - **C++**
            ```cpp
            auto message = std_msgs::msg::String();
            message.data = "mensaje";
            publisher_->publish(message);
            ```

    - **Temporizadores**
        - **Python**
            ```python
            self.timer = self.create_timer(timer_period, self.timer_callback)
            ```
        - **C++**
            ```cpp
            timer_ = this->create_wall_timer(
                500ms, std::bind(&MinimalPublisher::timer_callback, this));
            ```

        - **Creación de publisher/subscriber**
            - **Python**
                ```python
                self.publisher_ = self.create_publisher(String, 'topic', 10)
                ```
            - **C++**
                ```cpp
                publisher_ = this->create_publisher<std_msgs::msg::String>("topic", 10);
                ```

        - **Manejo de mensajes**
            - **Python**
                ```python
                msg = String()
                msg.data = "mensaje"
                self.publisher_.publish(msg)
                ```
            - **C++**
                ```cpp
                auto message = std_msgs::msg::String();
                message.data = "mensaje";
                publisher_->publish(message);
                ```

        - **Temporizadores**
            - **Python**
                ```python
                self.timer = self.create_timer(timer_period, self.timer_callback)
                ```
            - **C++**
                ```cpp
                timer_ = this->create_wall_timer(
                    500ms, std::bind(&MinimalPublisher::timer_callback, this));
                ```

        - **Build**
            - **Python:** utiliza `setup.py`
            - **C++:** utiliza `CMakeLists.txt`




4. **Enumera los parámetros necesarios en Colcon para compilar un solo paquete**  

    Para compilar un solo paquete con Colcon, se pueden utiliza los siguientes parámetros:

    - **`--packages-select <nombre_paquete>`**
        - Compila únicamente el paquete especificado.
        - Ejemplo: `colcon build --packages-select py_pubsub_example`


5. **¿Para qué sirve el parámetro `--symlink-install`? ¿Con qué lo utilizas?**  

    El parámetro `--symlink-install` en Colcon permite que, durante la instalación de los paquetes, en vez de copiar los archivos generados al directorio de instalación (`install/`), se creen enlaces simbólicos (symlinks) hacia los archivos originales.

6. **¿Para qué se utiliza el comando:**  
    `rosdep install --from-paths src -y --ignore-src`  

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
