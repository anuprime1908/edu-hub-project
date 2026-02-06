# Use the official lightweight Python image
FROM python:3.12-bullseye

# Set environment variables to keep Python from buffering and writing .pyc files
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set the working directory inside the container
WORKDIR /app

# Install system dependencies for MySQL and Pillow
RUN apt-get update && apt-get install -y \
    build-essential \
    libjpeg-dev \
    zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your application code
COPY . .

# Create the media directory inside the container
RUN mkdir -p /app/media

# Expose the port Django runs on
EXPOSE 8000

# The command to start the app
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "eduhub.wsgi"]