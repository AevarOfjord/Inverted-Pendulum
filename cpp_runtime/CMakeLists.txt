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

set(RUNTIME_SOURCES
    src/pendulum_runtime.cpp
)

foreach(link_count RANGE 1 7)
    set(GENERATED_DIR_${link_count} "${PENDULUM_PROJECT_ROOT}/c_generated_code/pendulum_${link_count}link_ocp")
    if(EXISTS "${GENERATED_DIR_${link_count}}")
        file(GLOB LINK_MODEL_SOURCES "${GENERATED_DIR_${link_count}}/cart_pendulum_${link_count}link_model/*.c")
        list(APPEND RUNTIME_SOURCES
            "${GENERATED_DIR_${link_count}}/acados_sim_solver_cart_pendulum_${link_count}link.c"
            ${LINK_MODEL_SOURCES}
        )
    endif()
endforeach()

add_executable(pendulum_runtime ${RUNTIME_SOURCES})

target_compile_definitions(pendulum_runtime PRIVATE PENDULUM_PROJECT_ROOT="${PENDULUM_PROJECT_ROOT}")

foreach(link_count RANGE 1 7)
    if(EXISTS "${GENERATED_DIR_${link_count}}")
        target_compile_definitions(pendulum_runtime PRIVATE HAS_PENDULUM_${link_count}LINK)
    endif()
endforeach()

target_include_directories(
    pendulum_runtime
    PRIVATE
        "${ACADOS_INCLUDE}"
        "${ACADOS_INCLUDE}/acados"
        "${ACADOS_INCLUDE}/blasfeo/include"
        "${ACADOS_INCLUDE}/hpipm/include"
        "${CMAKE_CURRENT_SOURCE_DIR}/include"
)

set(LINK_LIBRARIES "")
set(DYNAMIC_RPATH_DIRS "${RUNTIME_RPATH}")

foreach(link_count RANGE 1 7)
    if(EXISTS "${GENERATED_DIR_${link_count}}")
        target_include_directories(
            pendulum_runtime
            PRIVATE
                "${GENERATED_DIR_${link_count}}"
                "${GENERATED_DIR_${link_count}}/cart_pendulum_${link_count}link_model"
        )
        list(APPEND LINK_LIBRARIES "${GENERATED_DIR_${link_count}}/libacados_ocp_solver_cart_pendulum_${link_count}link${CMAKE_SHARED_LIBRARY_SUFFIX}")
        set(DYNAMIC_RPATH_DIRS "${DYNAMIC_RPATH_DIRS};${GENERATED_DIR_${link_count}}")
    endif()
endforeach()

target_link_directories(pendulum_runtime PRIVATE "${ACADOS_LIB_DIR}")

target_link_libraries(
    pendulum_runtime
    PRIVATE
        ${LINK_LIBRARIES}
        acados
        hpipm
        blasfeo
        qpOASES_e
)

set_target_properties(
    pendulum_runtime
    PROPERTIES
        BUILD_RPATH "${DYNAMIC_RPATH_DIRS}"
)

if(UNIX AND NOT APPLE)
    # acados itself links to qpOASES. The loader only uses the executable's search
    # path for such indirect dependencies when it is stored as RPATH, not RUNPATH.
    target_link_options(pendulum_runtime PRIVATE "-Wl,--disable-new-dtags")
endif()

if(APPLE)
    find_program(INSTALL_NAME_TOOL_EXECUTABLE install_name_tool REQUIRED)
    foreach(link_count RANGE 1 7)
        if(EXISTS "${GENERATED_DIR_${link_count}}")
            add_custom_command(
                TARGET pendulum_runtime
                POST_BUILD
                COMMAND "${INSTALL_NAME_TOOL_EXECUTABLE}"
                    -change "libacados_ocp_solver_cart_pendulum_${link_count}link${CMAKE_SHARED_LIBRARY_SUFFIX}"
                    "@rpath/libacados_ocp_solver_cart_pendulum_${link_count}link${CMAKE_SHARED_LIBRARY_SUFFIX}"
                    "$<TARGET_FILE:pendulum_runtime>"
            )
        endif()
    endforeach()
endif()
