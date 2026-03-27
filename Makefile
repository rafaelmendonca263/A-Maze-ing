# Variáveis
PYTHON = python3
MAIN = a_maze_ing.py
CLEAN_FILES = $(shell find . -name "*.pyc")

# Target padrão
all: run

# Executa o programa
run:
	$(PYTHON) $(MAIN)

# Limpa ficheiros binários e outputs
clean:
	rm -f $(CLEAN_FILES)
	rm -f output_maze.txt

# Regras opcionais para debugging
.PHONY: all run clean