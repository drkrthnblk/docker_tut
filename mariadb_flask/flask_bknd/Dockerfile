FROM python:3.14-slim


# Set a working directory inside the container
WORKDIR /docker-flask-app

# Set environment variables for Python
# this is needed to prevent Python from writing .pyc files to disc
# and to ensure that the output is sent straight to terminal (e.g., your container logs) without being first buffered
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Copy application files into the container
COPY . /docker-flask-app

# Install MariaDB development libraries
# The -y flag is crucial to automatically answer "yes" to prompts during installation in a non-interactive environment.
# rm -rf /var/lib/apt/lists/ removes the directory (and its contents) where apt stores package lists created by apt-get update
RUN apt-get update && apt-get install -y gcc libmariadb-dev curl && rm -rf /var/lib/apt/lists/

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt


# Define environment variables with default values for Gunicorn
ENV HOST=0.0.0.0 \
    PORT=5000 \
    WORKERS=2 \
    THREADS=2 \
    TIMEOUT=120

# Expose the port the app runs on
EXPOSE ${PORT}

# have to specify host to make it available outside the container
# CMD ["flask", "run", "--host", "0.0.0.0"]

# or run the app directly, this doesn't need the host flag
# CMD ["python", "app.py"]

# Use gunicorn to run the app, this is better for production
# Command to run the application with Gunicorn, using environment variables
# first app is the filename (app.py) second app is the Flask app variable inside that file
CMD ["sh", "-c", "gunicorn --reload --workers=${WORKERS} --threads=${THREADS} --timeout=${TIMEOUT} --bind=${HOST}:${PORT} app:app"]	