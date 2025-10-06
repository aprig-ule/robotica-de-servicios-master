cmake_minimum_required(VERSION 3.5)
project(py_pubsub_example)
find_package(ament_cmake REQUIRED)
find_package(rclpy REQUIRED)
find_package(std_msgs REQUIRED)
ament_python_install_package(${PROJECT_NAME})
install(
  DIRECTORY py_pubsub_example
  DESTINATION lib/python3.10/site-packages
)
ament_package()
