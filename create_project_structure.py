from pathlib import Path

folders = [
    "notebooks",
    "src",
    "src/physics",
    "src/visualization",
    "src/utils",
    "src/io",
    "tests",
    "docs",
    "data",
    "data/raw",
    "data/processed",
    "data/sample",
    "outputs",
    "outputs/figures",
    "outputs/reports",
    "outputs/logs",
    "app",
]

for folder in folders:
    Path(folder).mkdir(parents=True, exist_ok=True)

# Create __init__.py files
init_files = [
    "src/__init__.py",
    "src/physics/__init__.py",
    "src/visualization/__init__.py",
    "src/utils/__init__.py",
    "src/io/__init__.py",
]

for file in init_files:
    Path(file).touch(exist_ok=True)

# Create root files
root_files = [
    "README.md",
    ".gitignore",
    "LICENSE",
]

for file in root_files:
    Path(file).touch(exist_ok=True)

print(" Project structure created successfully!")