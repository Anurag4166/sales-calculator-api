import statistics


def calculate(operation: str, values: list[float]):
    if operation == "add":
        result = sum(values)

    elif operation == "subtract":
        result = values[0] - sum(values[1:])

    elif operation == "multiply":
        result = 1
        for value in values:
            result *= value

    elif operation == "divide":
        result = values[0]
        for value in values[1:]:
            if value == 0:
                raise ValueError("Division by zero is not allowed")
            result /= value

    elif operation == "average":
        result = statistics.mean(values)

    
    elif operation == "median":
        result = statistics.median(values)

    elif operation == "maximum":
        result = max(values)

    elif operation == "minimum":
        result = min(values)

    elif operation == "range":
        result = max(values) - min(values)

    
    elif operation == "variance":
        if len(values) != 2:
            raise ValueError("Variance requires actual and budget values")
        actual, budget = values
        result = actual - budget

    elif operation == "variance_percentage":
        if len(values) != 2:
            raise ValueError("Variance percentage requires actual and budget values")
        actual, budget = values
        if budget == 0:
            raise ValueError("Budget cannot be zero")
        result = ((actual - budget) / budget) * 100

    elif operation == "ratio":
        if len(values) != 2:
            raise ValueError("Ratio requires two values")
        first, second = values
        if second == 0:
            raise ValueError("Second value cannot be zero")
        result = first / second

    elif operation == "percentage":
        if len(values) != 2:
            raise ValueError("Percentage requires two values")
        result = (values[0] / 100) * values[1]

    elif operation == "share":
        if len(values) != 2:
            raise ValueError("Share requires channel value and total")

        channel_value, total = values

        if total == 0:
            raise ValueError("Cannot calculate share when total is zero")

        result = (channel_value / total) * 100

    elif operation == "growth":
        if len(values) != 2:
            raise ValueError("Growth requires old and new values")

        old_value, new_value = values

        if old_value == 0:
            raise ValueError("Cannot calculate growth from zero")

        result = ((new_value - old_value) / old_value) * 100

    elif operation == "difference":
        if len(values) != 2:
            raise ValueError("Difference requires two values")
        result = abs(values[0] - values[1])

    
    elif operation == "cagr":
        if len(values) != 3:
            raise ValueError(
                "CAGR requires beginning value, ending value, and number of years"
            )

        beginning_value, ending_value, years = values

        if beginning_value <= 0:
            raise ValueError("Beginning value must be greater than zero")

        if ending_value < 0:
            raise ValueError("Ending value cannot be negative")

        if years <= 0:
            raise ValueError("Number of years must be positive")

        result = (
            (ending_value / beginning_value) ** (1 / years) - 1
        ) * 100

    else:
        raise ValueError("Unsupported mathematical operation")

    return {
        "operation": operation,
        "input_values": values,
        "result": round(result, 4)
    }

