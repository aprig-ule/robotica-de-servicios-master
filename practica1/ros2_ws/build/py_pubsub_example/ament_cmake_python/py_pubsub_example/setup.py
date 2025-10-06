from setuptools import find_packages
from setuptools import setup

setup(
    name='py_pubsub_example',
    version='0.0.0',
    packages=find_packages(
        include=('py_pubsub_example', 'py_pubsub_example.*')),
)
