from setuptools import setup, find_packages

setup(
    name='predictor-hub',
    version='1.0',
    packages=find_packages(),
    install_requires=['scikit-learn', 'pandas', 'numpy']
)
