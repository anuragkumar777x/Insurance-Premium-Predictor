# use python 3.11 base image
FROM python:3.11-slim

# Set Working directory
WORKDIR /app

# COPY requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt


# copy rest of application code
COPY . . 


# expose the application
EXPOSE 8000

# command to start FASTAPI application
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]