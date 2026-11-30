all: c_generator

c_generator: main.cpp code_gen.cpp code_gen.h json.h
	g++ -std=c++11 -o c_generator code_gen.cpp main.cpp
