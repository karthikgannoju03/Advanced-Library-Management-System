from setuptools import find_packages, setup

setup(
    name="my-advanced-lib",
    version="0.1.0",
    description="Advanced Python concepts library with comprehensive testing",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.11",
    install_requires=[],
    entry_points={"console_scripts": ["my-advanced-lib=my_advanced_lib.cli:main"]},
)
