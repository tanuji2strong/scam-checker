# Start from an official image that already has Linux and Python
FROM python:3.14-slim

# All later steps happen inside this folder
WORKDIR /app

# Install libraries first, so Docker can reuse this step when only code changes
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the project files (.dockerignore keeps secrets out)
COPY . .

# Start the web server, accepting connections from outside the container
CMD ["fastapi", "run", "app.py", "--host", "0.0.0.0", "--port", "8000"]
