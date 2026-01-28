#include <pybind11/pybind11.h>

namespace py = pybind11;

int subtract(int i, int j) {
	return i - j;
}

PYBIND11_MODULE(my_module, m) {
	m.doc() = "pybind11 submodule example";
	m.def("subtract", &subtract, "A function that subtracts two numbers");
}
