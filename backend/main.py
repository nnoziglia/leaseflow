from fastapi import FastAPI

# Create an instance of the FastAPI class
app = FastAPI(title="LeaseFlow API")

# Define a route for the root URL
@app.get("/")
def read_root():
    """
    Root endpoint of the API.
    """
    return {"message": "Hello from LeaseFlow Backend"}