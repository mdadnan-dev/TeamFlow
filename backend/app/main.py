from fastapi import FastAPI

app = FastAPI(
    title = "Teamflow API", description = "Project for Teamflow", version = "0.1.0",
)


@app.get("/", tags=["General"])

def root():
    return{
        "message": "Welcome to Teamflow API",
    
        "version": app.version,
    }



@app.get("/health", tags=["Health"])

def health_check():
    return{
        "status": "healthy",

        "service": "teamflow-backend",
    }