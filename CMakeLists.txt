cmake_minimum_required(VERSION 3.16)
project(Programming_Study C CXX)

set(CMAKE_C_STANDARD 17)
set(CMAKE_C_EXTENSIONS ON)
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_EXTENSIONS ON)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

# Cada .c/.cpp com main() vira um executável próprio (fora do "all"), para o
# CLion gerar uma configuração de execução por arquivo.
# Arquivos sem main() (ex.: Linked Lists/Struct.c) são tratados como
# auxiliares e linkados aos executáveis da mesma pasta e linguagem.
file(GLOB_RECURSE SOURCES CONFIGURE_DEPENDS "${CMAKE_SOURCE_DIR}/*.c" "${CMAKE_SOURCE_DIR}/*.cpp")
list(FILTER SOURCES EXCLUDE REGEX "/(\\.idea|cmake-build-[^/]*|\\.git)/")

set(MAINS "")
set(HELPERS "")
foreach(src ${SOURCES})
    file(STRINGS "${src}" has_main REGEX "(^|[^A-Za-z0-9_])main[ \t]*\\(")
    if(has_main)
        list(APPEND MAINS "${src}")
    else()
        list(APPEND HELPERS "${src}")
    endif()
endforeach()

foreach(src ${MAINS})
    get_filename_component(dir "${src}" DIRECTORY)
    get_filename_component(ext "${src}" LAST_EXT)

    set(extra "")
    foreach(h ${HELPERS})
        get_filename_component(hdir "${h}" DIRECTORY)
        get_filename_component(hext "${h}" LAST_EXT)
        if(hdir STREQUAL dir AND hext STREQUAL ext)
            list(APPEND extra "${h}")
        endif()
    endforeach()

    file(RELATIVE_PATH rel "${CMAKE_SOURCE_DIR}" "${src}")
    string(REGEX REPLACE "[^A-Za-z0-9_]" "_" target "${rel}")
    add_executable(${target} EXCLUDE_FROM_ALL "${src}" ${extra})
    target_compile_definitions(${target} PRIVATE LOCAL)
    target_include_directories(${target} PRIVATE "${dir}")
    if(ext STREQUAL ".c")
        target_link_libraries(${target} PRIVATE m)
    endif()
endforeach()
