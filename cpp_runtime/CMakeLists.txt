cmake_minimum_required(VERSION 3.16)
project(pendulum_runtime LANGUAGES C CXX)

set(CMAKE_C_STANDARD 99)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

set(PENDULUM_PROJECT_ROOT "${CMAKE_CURRENT_SOURCE_DIR}/..")
set(ACADOS_ROOT "${PENDULUM_PROJECT_ROOT}/acados")
set(ACADOS_INCLUDE "${ACADOS_ROOT}/include")
set(ACADOS_LIB_DIR "${ACADOS_ROOT}/lib")
set(RUNTIME_RPATH "${ACADOS_LIB_DIR}")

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

foreach(link_count RANGE 1 7)
    set(GENERATED_DIR_${link_count} "${PENDULUM_PROJECT_ROOT}/c_generated_code/pendulum_${link_count}link_ocp")
    if(NOT EXISTS "${GENERATED_DIR_${link_count}}")
        message(FATAL_ERROR "Missing generated directory: ${GENERATED_DIR_${link_count}}. Run `python main.py --prepare-runtime --links ${link_count}` first.")
    endif()
endforeach()

set(RUNTIME_SOURCES
    src/pendulum_runtime.cpp
)

foreach(link_count RANGE 1 7)
    file(GLOB LINK_MODEL_SOURCES "${GENERATED_DIR_${link_count}}/cart_pendulum_${link_count}link_model/*.c")
    list(APPEND RUNTIME_SOURCES
        "${GENERATED_DIR_${link_count}}/acados_sim_solver_cart_pendulum_${link_count}link.c"
        ${LINK_MODEL_SOURCES}
    )
endforeach()

add_executable(pendulum_runtime ${RUNTIME_SOURCES})

target_compile_definitions(pendulum_runtime PRIVATE PENDULUM_PROJECT_ROOT="${PENDULUM_PROJECT_ROOT}")

target_include_directories(
    pendulum_runtime
    PRIVATE
        "${ACADOS_INCLUDE}"
        "${ACADOS_INCLUDE}/acados"
        "${ACADOS_INCLUDE}/blasfeo/include"
        "${ACADOS_INCLUDE}/hpipm/include"
        "${CMAKE_CURRENT_SOURCE_DIR}/include"
)

foreach(link_count RANGE 1 7)
    target_include_directories(
        pendulum_runtime
        PRIVATE
            "${GENERATED_DIR_${link_count}}"
            "${GENERATED_DIR_${link_count}}/cart_pendulum_${link_count}link_model"
    )
endforeach()

target_link_directories(pendulum_runtime PRIVATE "${ACADOS_LIB_DIR}")

target_link_libraries(
    pendulum_runtime
    PRIVATE
        "${GENERATED_DIR_1}/libacados_ocp_solver_cart_pendulum_1link${CMAKE_SHARED_LIBRARY_SUFFIX}"
        "${GENERATED_DIR_2}/libacados_ocp_solver_cart_pendulum_2link${CMAKE_SHARED_LIBRARY_SUFFIX}"
        "${GENERATED_DIR_3}/libacados_ocp_solver_cart_pendulum_3link${CMAKE_SHARED_LIBRARY_SUFFIX}"
        "${GENERATED_DIR_4}/libacados_ocp_solver_cart_pendulum_4link${CMAKE_SHARED_LIBRARY_SUFFIX}"
        "${GENERATED_DIR_5}/libacados_ocp_solver_cart_pendulum_5link${CMAKE_SHARED_LIBRARY_SUFFIX}"
        "${GENERATED_DIR_6}/libacados_ocp_solver_cart_pendulum_6link${CMAKE_SHARED_LIBRARY_SUFFIX}"
        "${GENERATED_DIR_7}/libacados_ocp_solver_cart_pendulum_7link${CMAKE_SHARED_LIBRARY_SUFFIX}"
        acados
        hpipm
        blasfeo
        qpOASES_e
)

set_target_properties(
    pendulum_runtime
    PROPERTIES
        BUILD_RPATH
            "${RUNTIME_RPATH};${GENERATED_DIR_1};${GENERATED_DIR_2};${GENERATED_DIR_3};${GENERATED_DIR_4};${GENERATED_DIR_5};${GENERATED_DIR_6};${GENERATED_DIR_7}"
)

if(APPLE)
    find_program(INSTALL_NAME_TOOL_EXECUTABLE install_name_tool REQUIRED)
    foreach(link_count RANGE 1 7)
        add_custom_command(
            TARGET pendulum_runtime
            POST_BUILD
            COMMAND "${INSTALL_NAME_TOOL_EXECUTABLE}"
                -change "libacados_ocp_solver_cart_pendulum_${link_count}link${CMAKE_SHARED_LIBRARY_SUFFIX}"
                "@rpath/libacados_ocp_solver_cart_pendulum_${link_count}link${CMAKE_SHARED_LIBRARY_SUFFIX}"
                "$<TARGET_FILE:pendulum_runtime>"
        )
    endforeach()
endif()
