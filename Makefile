
Name = A-Maze-ing

SRCS = a_maze_ing.py \
	   parsing/config_parser.py \
	   maze/generator.py \
	   maze/solver.py \
	   utils/utils.py

OBJS = $(SRCS:.py=.o)

main: $(OBJS)
	@echo "All files compiled successfully."

install: main
	@echo "Installing the program..."
	@cp a_maze_ing.py /usr/local/bin/a_maze_ing
	@chmod +x /usr/local/bin/a_maze_ing
	@echo "Installation complete."  # Ainda não tens os add-ons visuais.

run:
	@echo "Running the program..."
	@python a_maze_ing.py

%.o: %.py
	@echo "Compiling $<..."
	@python -m py_compile $<
	@mv $<c $@

clean:
	@echo "Cleaning up..."
	@rm -f $(OBJS)
	@find . -name "__pycache__" -type d -exec rm -rf {} + -o -name "*.pyc" -type f -delete
	@echo "Cleanup complete."

debug: main
	@echo "Debugging the program..."
	@python -m pdb a_maze_ing.py
	@echo "Debugging complete."

lint:
	@echo "Linting the code..."
	@flake8 --max-line-length=88 --exclude=__pycache__,*.pyc .
	@echo "Linting complete."

lint-strict:
	@echo "Strict linting the code..."
	@flake8 --max-line-length=88 --exclude=__pycache__,*.pyc --select=E,W,F .
	@echo "Strict linting complete."

.PHONY: all clean debug lint install run lint-strict