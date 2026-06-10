'''Start command for the project.
Starts the dev server.'''

# ? IMPORTS
from main import server

# ! START FUNCTION
if (__name__ == "__main__"):
    server.run(debug=True, host='0.0.0.0')