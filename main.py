
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from calculator import calculate

app = FastAPI(
    title="Sales Calculator API",
    description="Performs mathematical calculations on sales data.",
    version="1.2.0"
)


# Existing single calculation request
class CalculationRequest(BaseModel):
    operation: str = Field(
        description=(
            "Operations: add, subtract, multiply, divide, average, "
            "percentage, share, growth, difference, cagr, median, "
            "maximum, minimum, range, variance, "
            "variance_percentage, ratio"
        )
    )
    values: list[float] = Field(
        description="Numbers required for the calculation",
        min_length=1
    )


# One calculation inside a batch
class BatchCalculation(BaseModel):
    id: str = Field(
        description="Unique identifier for this calculation"
    )
    operation: str = Field(
        description=(
            "Operation: add, subtract, multiply, divide, average, "
            "percentage, share, growth, difference, cagr, median, "
            "maximum, minimum, range, variance, "
            "variance_percentage, ratio"
        )
    )
    values: list[float] = Field(min_length=1)


# Batch request containing multiple calculations
class BatchCalculationRequest(BaseModel):
    calculations: list[BatchCalculation] = Field(min_length=1)


@app.get("/health")
def health_check():
    return {"status": "healthy"}


# Existing single calculation endpoint
@app.post("/calculate")
def perform_calculation(request: CalculationRequest):
    try:
        return calculate(
            request.operation.lower(),
            request.values
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# Batch calculation endpoint
@app.post("/calculate/batch")
def perform_batch_calculation(request: BatchCalculationRequest):

    results = []

    for item in request.calculations:
        try:
            result = calculate(
                item.operation.lower(),
                item.values
            )

            results.append({
                "id": item.id,
                "status": "success",
                "result": result["result"]
            })

        except ValueError as e:
            results.append({
                "id": item.id,
                "status": "error",
                "error": str(e)
            })

    return {
        "total_calculations": len(request.calculations),
        "results": results
    }
