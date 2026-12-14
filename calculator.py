import math
import statistics


def calculate(operation: str, values: list[float]):
    if not values:
        raise ValueError("Values list cannot be empty")
    if not all(math.isfinite(v) for v in values):
        raise ValueError("All input values must be finite numbers")

    operation = operation.strip().lower()

    if operation == "add":
        result = sum(values)

    elif operation == "subtract":
        if len(values) < 2:
            raise ValueError("Subtract requires at least two values")
        result = values[0] - sum(values[1:])

    elif operation == "multiply":
        result = 1.0
        for value in values:
            result *= value

    elif operation == "divide":
        if len(values) < 2:
            raise ValueError("Divide requires at least two values")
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
            raise ValueError("Percentage requires percent and base value")
        result = (values[0] / 100) * values[1]

    elif operation == "share":
        if len(values) != 2:
            raise ValueError("Share requires channel/part value and total")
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
        result = ((ending_value / beginning_value) ** (1 / years) - 1) * 100

    # Real Estate Sales Operations

    elif operation == "sales_target_achievement":
        if len(values) != 2:
            raise ValueError("Requires actual sales and target sales")
        actual_sales, target_sales = values
        if target_sales == 0:
            raise ValueError("Target sales cannot be zero")
        result = (actual_sales / target_sales) * 100

    elif operation == "average_booking_value":
        if len(values) != 2:
            raise ValueError("Requires total booking value and number of bookings")
        total_booking_value, number_of_bookings = values
        if number_of_bookings <= 0:
            raise ValueError("Number of bookings must be greater than zero")
        result = total_booking_value / number_of_bookings

    elif operation == "booking_conversion_rate":
        if len(values) != 2:
            raise ValueError("Requires bookings and enquiries")
        bookings, enquiries = values
        if enquiries == 0:
            raise ValueError("Enquiries cannot be zero")
        result = (bookings / enquiries) * 100

    elif operation == "cancellation_rate":
        if len(values) != 2:
            raise ValueError("Requires cancelled bookings and total bookings")
        cancelled_bookings, total_bookings = values
        if total_bookings == 0:
            raise ValueError("Total bookings cannot be zero")
        result = (cancelled_bookings / total_bookings) * 100

    elif operation == "net_bookings":
        if len(values) != 2:
            raise ValueError("Requires total bookings and cancelled bookings")
        total_bookings, cancelled_bookings = values
        result = total_bookings - cancelled_bookings

    elif operation == "collection_efficiency":
        if len(values) != 2:
            raise ValueError("Requires collected amount and amount due")
        collected_amount, amount_due = values
        if amount_due == 0:
            raise ValueError("Amount due cannot be zero")
        result = (collected_amount / amount_due) * 100

    elif operation == "outstanding_amount":
        if len(values) != 2:
            raise ValueError("Requires total due and amount collected")
        total_due, amount_collected = values
        result = total_due - amount_collected

    elif operation == "inventory_sold_percentage":
        if len(values) != 2:
            raise ValueError("Requires sold units and total units")
        sold_units, total_units = values
        if total_units == 0:
            raise ValueError("Total units cannot be zero")
        result = (sold_units / total_units) * 100

    else:
        raise ValueError(f"Unsupported mathematical operation: {operation}")

    if not math.isfinite(result):
        raise ValueError("Calculation produced a non-finite result")

    return {
        "operation": operation,
        "input_values": values,
        "result": round(result, 4),
    }