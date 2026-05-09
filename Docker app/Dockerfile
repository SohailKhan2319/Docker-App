# Use a stable Python base
FROM python:3.9-slim

# Set the folder inside the container
WORKDIR /app

# Copy all your files (app.py, requirements.txt, etc.) into the container
COPY . .

# Install Flask and other dependencies
RUN pip install Flask  

# Tell Docker to listen on port 5000
EXPOSE 5000

# Start the app
CMD ["python", "app.py"]