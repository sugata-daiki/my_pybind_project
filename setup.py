from setuptools import setup, Extension
import os

pybind11_include = os.path.join(os.path.dirname(__file__), "external", "pybind11", "include")

ext_modules = [
        Extension(
            "my_module", 
            ["src/main.cpp"], 
            include_dirs=[pybind11_include], 
            language='c++'
        ),
]

setup(
        name="my_module", 
        version="0.0.1", 
        ext_modules=ext_modules,
)
