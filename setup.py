from setuptools import setup

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="termonalisa",
    version="1.0.0",
    author="emre maras",
    author_github="https://github.com/emrelive",
    description="Transform your images into ASCII art in the terminal",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/emrelive/termonalisa",
    py_modules=["termonalisa"],
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
    install_requires=[
        "Pillow>=8.0.0",
        "colorama>=0.4.0",
    ],
    entry_points={
        "console_scripts": [
            "termonalisa=termonalisa:main",
        ],
    },
)
