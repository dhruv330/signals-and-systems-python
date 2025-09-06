from setuptools import setup, find_packages

setup(
    name="ICT_Dhruv_92510133029",                 # This is the name for pip install
    version="0.1",
    author="Dhruv Gohel",
    description="Signal processing package for unitary, trig, and operations",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    packages=find_packages(),             # Automatically finds your package folder
    install_requires=["numpy", "matplotlib"],  # Dependencies
    python_requires='>=3.7',
)
