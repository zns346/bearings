cmake_minimum_required(VERSION 3.10)
project(vector_engine)

set(CMAKE_CXX_STANDARD 17)

find_package(Faiss REQUIRED)

add_library(vector_engine SHARED vector_engine.cpp)
target_link_libraries(vector_engine PRIVATE faiss)
