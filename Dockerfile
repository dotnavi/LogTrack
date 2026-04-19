# Step 1: Use an official lightweight Python image
FROM python:3.9-slim

# Step 2: Set the working directory inside the container
WORKDIR /app

# Step 3: Copy the requirements file and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Step 4: Copy the rest of your application code
COPY . .

# Step 5: Tell Docker which port the app runs on
EXPOSE 5000

# Step 6: The command to run your app
CMD ["python", "app.py"]