cmake_minimum_required(VERSION 3.16)
project(pendulum_runtime LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
if(NOT CMAKE_BUILD_TYPE)
    set(CMAKE_BUILD_TYPE Release)
endif()

set(PENDULUM_PROJECT_ROOT "${CMAKE_CURRENT_SOURCE_DIR}/..")
set(SOLVER_DIR "${PENDULUM_PROJECT_ROOT}/cpp_solver")

# The controller and its solver need nothing but a C++17 compiler, so another program,
# such as one that drives real hardware, can link this library on its own.
add_library(pendulum_controller STATIC "${SOLVER_DIR}/chain_solver.cpp" "${SOLVER_DIR}/controller.cpp"
            "${SOLVER_DIR}/state_estimator.cpp")
target_include_directories(pendulum_controller PUBLIC "${SOLVER_DIR}")
if(CMAKE_SYSTEM_PROCESSOR MATCHES "^(arm64|aarch64)$")
    target_compile_options(pendulum_controller PRIVATE -O3 -fno-math-errno -mcpu=native)
else()
    target_compile_options(pendulum_controller PRIVATE -O3 -fno-math-errno -march=native)
endif()

add_executable(pendulum_runtime src/pendulum_runtime.cpp)
target_compile_definitions(pendulum_runtime PRIVATE PENDULUM_PROJECT_ROOT="${PENDULUM_PROJECT_ROOT}")
target_include_directories(pendulum_runtime PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_link_libraries(pendulum_runtime PRIVATE pendulum_controller)
