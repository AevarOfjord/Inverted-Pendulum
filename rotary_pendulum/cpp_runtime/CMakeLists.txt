cmake_minimum_required(VERSION 3.16)
project(furuta_runtime LANGUAGES C CXX)

set(CMAKE_C_STANDARD 99)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

set(FURUTA_PROJECT_ROOT "${CMAKE_CURRENT_SOURCE_DIR}/..")
set(ACADOS_ROOT "${FURUTA_PROJECT_ROOT}/../acados")
set(ACADOS_INCLUDE "${ACADOS_ROOT}/include")
set(ACADOS_LIB_DIR "${ACADOS_ROOT}/lib")
set(RUNTIME_RPATH "${ACADOS_LIB_DIR}")
set(GENERATED_DIR "${FURUTA_PROJECT_ROOT}/c_generated_code/furuta_ocp")

if(APPLE)
    find_program(BREW_EXECUTABLE brew)
    if(BREW_EXECUTABLE)
        execute_process(
            COMMAND "${BREW_EXECUTABLE}" --prefix libomp
            OUTPUT_VARIABLE LIBOMP_PREFIX
            OUTPUT_STRIP_TRAILING_WHITESPACE
            ERROR_QUIET
        )
        if(LIBOMP_PREFIX AND EXISTS "${LIBOMP_PREFIX}/lib")
            list(APPEND RUNTIME_RPATH "${LIBOMP_PREFIX}/lib")
        endif()
    endif()
endif()

if(NOT EXISTS "${GENERATED_DIR}")
    message(FATAL_ERROR
        "Missing generated directory: ${GENERATED_DIR}. "
        "Run `python main.py --prepare-runtime` first."
    )
endif()

file(GLOB MODEL_SOURCES "${GENERATED_DIR}/furuta_pendulum_model/*.c")

set(RUNTIME_SOURCES
    src/furuta_runtime.cpp
    "${GENERATED_DIR}/acados_sim_solver_furuta_pendulum.c"
    ${MODEL_SOURCES}
)

add_executable(furuta_runtime ${RUNTIME_SOURCES})

target_compile_definitions(furuta_runtime PRIVATE
    FURUTA_PROJECT_ROOT="${FURUTA_PROJECT_ROOT}"
)

target_include_directories(
    furuta_runtime
    PRIVATE
        "${ACADOS_INCLUDE}"
        "${ACADOS_INCLUDE}/acados"
        "${ACADOS_INCLUDE}/blasfeo/include"
        "${ACADOS_INCLUDE}/hpipm/include"
        "${GENERATED_DIR}"
        "${GENERATED_DIR}/furuta_pendulum_model"
)

target_link_directories(furuta_runtime PRIVATE "${ACADOS_LIB_DIR}")

target_link_libraries(
    furuta_runtime
    PRIVATE
        "${GENERATED_DIR}/libacados_ocp_solver_furuta_pendulum${CMAKE_SHARED_LIBRARY_SUFFIX}"
        acados
        hpipm
        blasfeo
        qpOASES_e
)

set_target_properties(
    furuta_runtime
    PROPERTIES
        BUILD_RPATH "${RUNTIME_RPATH};${GENERATED_DIR}"
)

if(APPLE)
    find_program(INSTALL_NAME_TOOL_EXECUTABLE install_name_tool REQUIRED)
    add_custom_command(
        TARGET furuta_runtime
        POST_BUILD
        COMMAND "${INSTALL_NAME_TOOL_EXECUTABLE}"
            -change "libacados_ocp_solver_furuta_pendulum${CMAKE_SHARED_LIBRARY_SUFFIX}"
            "@rpath/libacados_ocp_solver_furuta_pendulum${CMAKE_SHARED_LIBRARY_SUFFIX}"
            "$<TARGET_FILE:furuta_runtime>"
    )
endif()
