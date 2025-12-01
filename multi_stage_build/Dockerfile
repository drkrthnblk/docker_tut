# ******************** [Stage 1] Builder: Create Wheel files ********************
FROM python:3.14-slim as builder

# Install essential packages for compilation (not included in final image)
RUN apt-get update && apt-get install -y \
    build-essential \
    gcc \
    libmariadb-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /docker-flask-app

COPY . .

# Upgrade pip and install wheel
RUN pip install --upgrade pip setuptools wheel

# Build wheel for dependencies
# /docker-flask-app/wheels - location for wheels directory - contains wheel files of all dependencies
RUN pip wheel --no-cache-dir --no-deps --wheel-dir /docker-flask-app/wheels -r requirements.txt

# Build wheel for your Flask app
# generates the wheel for app inside docker-flask-app/wheels
RUN python setup.py bdist_wheel --dist-dir /docker-flask-app/wheels


# ******************** [Stage 2] Final: Runtime image ********************
FROM python:3.14-slim

WORKDIR /app

# Install essential packages for compilation (not included in final image)
RUN apt-get update && apt-get install -y \
    build-essential \
    gcc \
    libmariadb-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install runtime dependencies
RUN pip install --upgrade pip setuptools wheel

# Copy and install wheels (dependencies + app)
COPY --from=builder /docker-flask-app/wheels /wheels
RUN pip install --no-cache-dir --no-index --find-links=/wheels --no-deps /wheels/*.whl

# Optional: Clean up wheels
RUN rm -rf /wheels


# Copy only the Wheel files generated in the Builder stage
# COPY --from=builder /docker-flask-app/wheels /wheels
# COPY --from=builder /docker-flask-app/requirements.txt .

# Install packages using the Wheel files
# --no-index: Ignores PyPI indexes and only looks for local files
# --find-links: Specifies the path to look for packages to install
# RUN pip install --no-cache --no-index --find-links=/wheels -r requirements.txt \
#     && rm -rf /wheels

# Copy application code
# COPY . .

# Set environment variables for Python
# this is needed to prevent Python from writing .pyc files to disc
# and to ensure that the output is sent straight to terminal (e.g., your container logs) without being first buffered
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Define environment variables with default values for Gunicorn
ENV HOST=0.0.0.0 \
    PORT=5000 \
    WORKERS=2 \
    THREADS=2 \
    TIMEOUT=120

# Expose the port the app runs on
EXPOSE ${PORT}

ENV FLASK_APP=multi_stage_flask_app.app

# have to specify host to make it available outside the container
# CMD ["flask", "run", "--host", "0.0.0.0"]

# or run the app directly, this doesn't need the host flag
# CMD ["python", "app.py"]

# Use gunicorn to run the app, this is better for production
# Command to run the application with Gunicorn, using environment variables
# first app is the filename (app.py) second app is the Flask app variable inside that file
CMD ["sh", "-c", "gunicorn --reload --workers=${WORKERS} --threads=${THREADS} --timeout=${TIMEOUT} --bind=${HOST}:${PORT} multi_stage_flask_app.app:app"]