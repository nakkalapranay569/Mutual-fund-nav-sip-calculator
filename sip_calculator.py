def calculate_sip(monthly_amount, annual_return_percent, years):

    months = years * 12

    monthly_rate = (annual_return_percent / 100) / 12

    if monthly_rate == 0:
        future_value = monthly_amount * months
    else:
        future_value = monthly_amount * (
            ((1 + monthly_rate) ** months - 1)
            / monthly_rate
        )

    invested = monthly_amount * months

    gain = future_value - invested

    return {
        "invested": invested,
        "future_value": future_value,
        "gain": gain,
        "months": months
    }