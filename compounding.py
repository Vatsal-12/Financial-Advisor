def compound_value(principal, annual_return_percent, years):
    r = annual_return_percent / 100
    return principal * (1 + r) ** years