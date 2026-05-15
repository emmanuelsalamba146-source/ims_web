# Use Python 3.11 as the base image
# This is like saying "start from a computer that already has Python installed"
FROM python:3.11-slim

# Set environment variables
# These make Python run better in containers
ENV PYTHONDONTWRITEBYTECODE=1    # Don't create .pyc files
ENV PYTHONUNBUFFERED=1           # Print output directly (no buffering)

# Set the working directory inside the container
# All commands will run from this folder
WORKDIR /app

# Install system dependencies needed for Python packages
# These are like "apt-get install" commands for Linux
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements.txt first (for better caching)
# Docker caches each step. If requirements.txt hasn't changed,
# it won't reinstall packages (saves time)
COPY requirements.txt .

# Install Python packages
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire backend project into the container
COPY . .

# Create directories for media and static files
RUN mkdir -p /app/media /app/static

# Expose port 8000 (Django's default port)
EXPOSE 8000

# Command to run when container starts
# This runs Django's development server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]