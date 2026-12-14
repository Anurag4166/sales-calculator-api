from enum import Enum
import math
import os
from typing import Annotated, Any, Literal, Optional

from fastapi import FastAPI
from pydantic import BaseModel, BeforeValidator, Field, field_validator

from calculator import calculate


class OperationType(str, Enum):
    ADD = "add"
    SUBTRACT = "subtract"
    MULTIPLY = "multiply"
    DIVIDE = "divide"
    AVERAGE = "average"
    PERCENTAGE = "percentage"
    SHARE = "share"
    GROWTH = "growth"
    DIFFERENCE = "difference"
    CAGR = "cagr"
    MEDIAN = "median"
    MAXIMUM = "maximum"
    MINIMUM = "minimum"
    RANGE = "range"
    VARIANCE = "variance"
    VARIANCE_PERCENTAGE = "variance_percentage"
    RATIO = "ratio"
    SALES_TARGET_ACHIEVEMENT = "sales_target_achievement"
    AVERAGE_BOOKING_VALUE = "average_booking_value"
    BOOKING_CONVERSION_RATE = "booking_conversion_rate"
    CANCELLATION_RATE = "cancellation_rate"
    NET_BOOKINGS = "net_bookings"
    COLLECTION_EFFICIENCY = "collection_efficiency"
    OUTSTANDING_AMOUNT = "outstanding_amount"
    INVENTORY_SOLD_PERCENTAGE = "inventory_sold_percentage"


def _normalize_operation(value: Any) -> Any:
    if isinstance(value, str):
        return value.strip().lower()
    return value


NormalizedOperation = Annotated[
    OperationType,
    BeforeValidator(_normalize_operation),
]


class BatchCalculation(BaseModel):
    id: str = Field(
        min_length=1,
        description="Unique identifier for this calculation (e.g., 'fy25_yoy_growth', 'broker_share').",
    )
    operation: NormalizedOperation = Field(
        description=(
            "Exact operation name and required `values` order: "
            "add [v1, v2, ...]; subtract [v1, v2, ...] (v1 - sum(v2..)); "
            "multiply [v1, v2, ...]; divide [v1, v2, ...] (v1 / v2 / ...); "
            "average [v1, v2, ...]; median [v1, v2, ...]; "
            "maximum [v1, v2, ...]; minimum [v1, v2, ...]; range [v1, v2, ...]; "
            "variance [actual, budget] (actual - budget); "
            "variance_percentage [actual, budget]; "
            "ratio [first, second] (first / second); "
            "percentage [percent, base] ((percent / 100) * base — use 'share' for part/total %); "
            "share [part_or_channel_value, total] ((part / total) * 100); "
            "growth [old_value, new_value] (((new - old) / old) * 100); "
            "difference [v1, v2] (abs(v1 - v2)); "
            "cagr [beginning_value, ending_value, years]; "
            "sales_target_achievement [actual_sales, target_sales]; "
            "average_booking_value [total_booking_value, number_of_bookings]; "
            "booking_conversion_rate [bookings, enquiries]; "
            "cancellation_rate [cancelled_bookings, total_bookings]; "
            "net_bookings [total_bookings, cancelled_bookings]; "
            "collection_efficiency [collected_amount, amount_due]; "
            "outstanding_amount [total_due, amount_collected]; "
            "inventory_sold_percentage [sold_units, total_units]."
        )
    )
    values: list[float] = Field(
        min_length=1,
        description="Ordered list of numeric inputs matching the chosen operation's argument order.",
    )

    @field_validator("values")
    @classmethod
    def check_finite_values(cls, v: list[float]) -> list[float]:
        if not all(math.isfinite(x) for x in v):
            raise ValueError("All values must be finite numbers (no NaN or Infinity).")
        return v


class BatchCalculationRequest(BaseModel):
    calculations: list[BatchCalculation] = Field(
        min_length=1,
        description="List of one or more calculations to run in a single batch.",
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "calculations": [
                        {
                            "id": "total_sales_fy25",
                            "operation": "add",
                            "values": [4500000.0, 5500000.0],
                        },
                        {
                            "id": "yoy_growth",
                            "operation": "growth",
                            "values": [8000000.0, 10000000.0],
                        },
                        {
                            "id": "broker_share",
                            "operation": "share",
                            "values": [4500000.0, 10000000.0],
                        },
                        {
                            "id": "q1_cancellation_rate",
                            "operation": "cancellation_rate",
                            "values": [12.0, 150.0],
                        },
                        {
                            "id": "q1_net_bookings",
                            "operation": "net_bookings",
                            "values": [150.0, 12.0],
                        },
                    ]
                }
            ]
        }
    }


class BatchCalculationItemResult(BaseModel):
    id: str
    operation: OperationType
    status: Literal["success", "error"]
    result: Optional[float] = None
    error: Optional[str] = None


class BatchCalculationResponse(BaseModel):
    total_calculations: int
    results: list[BatchCalculationItemResult]


public_base_url = os.getenv("PUBLIC_BASE_URL")

app = FastAPI(
    title="Sales Calculator API",
    description=(
        "Deterministic calculation engine for all Wave sales and real-estate metrics. "
        "Always invoke /calculate/batch for sums, averages, shares, growth rates, CAGR, "
        "variances, cancellation rates, conversion rates, and collection efficiency."
    ),
    version="1.4.0",
    servers=[{"url": public_base_url}] if public_base_url else None,
)


@app.get("/health", include_in_schema=False)
def health_check():
    return {"status": "healthy"}


@app.post(
    "/calculate/batch",
    operation_id="perform_batch_calculation",
    summary="Perform one or more sales or real-estate calculations",
    description=(
        "REQUIRED for ALL arithmetic and business KPI calculations (single or multiple). "
        "Use `share` for percentage share (part/total * 100) and `growth` with [old_value, new_value] "
        "for MoM/QoQ/YoY growth."
    ),
    response_model=BatchCalculationResponse,
    response_model_exclude_none=True,
)
def perform_batch_calculation(request: BatchCalculationRequest) -> BatchCalculationResponse:
    results: list[BatchCalculationItemResult] = []

    for item in request.calculations:
        try:
            output = calculate(item.operation.value, item.values)
            value = output["result"]

            results.append(
                BatchCalculationItemResult(
                    id=item.id,
                    operation=item.operation,
                    status="success",
                    result=float(value),
                )
            )
        except (ValueError, ZeroDivisionError, TypeError, IndexError, KeyError, ArithmeticError) as e:
            results.append(
                BatchCalculationItemResult(
                    id=item.id,
                    operation=item.operation,
                    status="error",
                    error=str(e),
                )
            )

    return BatchCalculationResponse(
        total_calculations=len(request.calculations),
        results=results,
    )