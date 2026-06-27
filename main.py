import numpy as np
import pandas as pd
from Finding_best_sector import risk_report
from compounding import compound_value
import numpy as np
import pandas as pd
from mutual_funds import mutual
from bonds import bond

risk_ability = 0
investment_duration = 0
investment_amount = 0

while True:
    print("Enter your Risk Ability:")
    print("1. Very High Risk")
    print("2. High Risk")
    print("3. Medium Risk")
    print("4. Low Risk")
    print("5. Very Low Risk")
    risk_ability = int(input("Enter your choice (1-5): "))
    if risk_ability < 1 or risk_ability > 5:
        print("Invalid choice. Please enter a number between 1 and 5.")
    else:
        break
    
investment_duration = int(input("Enter your Investment Duration(in years):"))
investment_amount = int(input("Enter your Investment Amount(Min Rs.100):"))
    
print("Your Risk Ability is:", risk_ability)
print("Your Investment Duration is:", investment_duration)
print("Your Investment Amount is:", investment_amount)


if(risk_ability == 1):
    print("\nOptimum Risk Portfolio")
    best_sector, min_vol_weights, max_sharpe_weights, max_optimum_risk_return, max_minimum_risk_return=risk_report()
    print("Best Sector", best_sector[1])
    print(f"\nExpected Annual Return: {max_optimum_risk_return*100:.2f}%")
    print("\nStock \t Amount to Invest")
    for stock, weight in max_sharpe_weights.items():
        print(f"{stock} \t {weight*investment_amount:.0f}")
        
    print(f"\nFuture Value of Investment: {compound_value(investment_amount, max_optimum_risk_return*100, investment_duration):.2f}")
    
    
elif(risk_ability == 2):

    print("\nMinimum Risk Portfolio")
    best_sector, min_vol_weights, max_sharpe_weights, max_optimum_risk_return, max_minimum_risk_return=risk_report()
    print("Best Sector:", best_sector[0])
    print(f"\nExpected Annual Return: {max_minimum_risk_return*100:.2f}%")
    print("\nStock \t Amount to Invest")
    for stock, weight in min_vol_weights.items():
        print(f"{stock} \t {weight*investment_amount:.0f}")
    
    print(f"\nFuture Value of Investment: {compound_value(investment_amount, max_minimum_risk_return*100, investment_duration):.2f}")
    
    
elif(risk_ability == 3):
    print("\nMutual Funds Portfolio")
    mutual(investment_duration,investment_amount)
    
elif(risk_ability == 4):
    print("\nBonds Portfolio")
    bond(investment_amount)

    
elif(risk_ability == 5):
    print("\nFD Portfolio")