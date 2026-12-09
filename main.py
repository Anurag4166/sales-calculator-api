
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from calculator import calculate

app = FastAPI(
    title="Sales Calculator API",
    description="Performs mathematical calculations on sales data.",
    version="1.0.0"
)


class CalculationRequest(BaseModel):
    operation: str = Field(
        description="Operation: add, subtract, multiply, divide, average, percentage, growth, difference"
    )
    values: list[float] = Field(
        description="Numbers required for the calculation",
        min_length=1
    )


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/calculate")
def perform_calculation(request: CalculationRequest):
    try:
        result = calculate(
            request.operation.lower(),
            request.values
        )
        return result

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
