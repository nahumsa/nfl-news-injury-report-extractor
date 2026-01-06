# Use an official Python runtime as a parent image
FROM python:3.12-slim

# Set the working directory in the container
WORKDIR /app

# Copy the dependency files to the working directory
COPY pyproject.toml uv.lock ./

# Install uv and dependencies
RUN pip install uv
RUN uv pip install --system --no-cache .

# Copy the rest of the application's code to the working directory
COPY . .

# Command to run the application
CMD ["python", "src/main.py"]
