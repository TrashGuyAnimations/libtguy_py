cmake_minimum_required(VERSION 3.23)

project(tguy_python LANGUAGES C)

set(BUILD_SHARED_LIBS ON)

include(FetchContent)

include(FetchContent)
FetchContent_Declare(
    TGuy
    GIT_REPOSITORY https://github.com/Wirtos/libtguy
    GIT_TAG v0.20.0
)
FetchContent_MakeAvailable(TGuy)

install(
    TARGETS TGuy
    COMPONENT python
    LIBRARY DESTINATION ${SKBUILD_PROJECT_NAME}
    RUNTIME DESTINATION ${SKBUILD_PROJECT_NAME}
)
