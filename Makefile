# Variables
ENV_NAME = TroubleShootingAgent
PYTHON = python
SCRIPTS_DIR = src

# Default Task
.PHONY: help
help:
    @echo "Available commands:"
    @echo "  make setup        Create conda environment"
    @echo "  make update       Update conda environment"
    @echo "  make run          Run main script"
    @echo "  make clean        Clean cache"

# Create environment
.PHONY: setup
setup:
    conda env create -f environment.yml

# Update environment
.PHONY: update
update:
    conda env update -f environment.yml --prune

# Run the main script:
.PHONY: run
run:
    conda run -n $(ENV_NAME) $(PYTHON) $(SCRIPTS_DIR)/generatedata.py
    conda run -n $(ENV_NAME) $(PYTHON) $(SCRIPTS_DIR)/main.py

# Clean cache
clean:
    find . -type d -name "__pycache__" -exec rm -r {} +
    find . -type f -name "*.pyc" -delete
