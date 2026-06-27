import numpy as np
import pandas as pd
import skfuzzy as fuzz
from skfuzzy import control as ctrl

def mutual(years_input,amount_input):
    if years_input not in [1,3,5]:
        print("Invalid input. Defaulting to 5-year returns.")
        years = 5
    else:
        years = int(years_input)

    # --- Step 2: Map return period to CSV column ---
    return_column_map = {
        1: 'returns_1yr',
        3: 'returns_3yr',
        5: 'returns_5yr'
    }
    selected_return_column = return_column_map[years]

    # --- Step 3: Load and clean dataset ---
    df = pd.read_csv("mutual_funds_india_detailed.csv")
    required_columns = [selected_return_column, 'expense_ratio', 'fund_size_cr']
    df = df[required_columns].dropna()

    # Rename for simplicity
    df = df.rename(columns={
        selected_return_column: 'returns',
        'expense_ratio': 'expense',
        'fund_size_cr': 'fund_size'
    })

    # --- Step 4: Define fuzzy variables ---
    returns = ctrl.Antecedent(np.arange(0, 31, 1), 'returns')
    expense = ctrl.Antecedent(np.arange(0, 3.1, 0.1), 'expense')
    fund_size = ctrl.Antecedent(np.arange(0, 10001, 100), 'fund_size')
    risk = ctrl.Consequent(np.arange(0, 11, 1), 'risk')

    returns['low'] = fuzz.trimf(returns.universe, [0, 0, 10])
    returns['medium'] = fuzz.trimf(returns.universe, [5, 15, 25])
    returns['high'] = fuzz.trimf(returns.universe, [20, 30, 30])

    expense['low'] = fuzz.trimf(expense.universe, [0, 0, 1])
    expense['medium'] = fuzz.trimf(expense.universe, [0.5, 1.5, 2.5])
    expense['high'] = fuzz.trimf(expense.universe, [2, 3, 3])

    fund_size['small'] = fuzz.trimf(fund_size.universe, [0, 0, 3000])
    fund_size['medium'] = fuzz.trimf(fund_size.universe, [2000, 5000, 8000])
    fund_size['large'] = fuzz.trimf(fund_size.universe, [7000, 10000, 10000])

    risk['low'] = fuzz.trimf(risk.universe, [0, 0, 3])
    risk['medium'] = fuzz.trimf(risk.universe, [2, 5, 8])
    risk['high'] = fuzz.trimf(risk.universe, [7, 10, 10])

    # --- Step 5: Define fuzzy rules ---
    rule1 = ctrl.Rule(returns['high'] & expense['low'] & fund_size['large'], risk['low'])
    rule2 = ctrl.Rule(returns['medium'] & expense['medium'] & fund_size['medium'], risk['medium'])
    rule3 = ctrl.Rule(returns['low'] | expense['high'] | fund_size['small'], risk['high'])

    risk_ctrl = ctrl.ControlSystem([rule1, rule2, rule3])

    # --- Step 6: Apply fuzzy logic ---
    def clamp(val, min_val, max_val):
        return max(min(val, max_val), min_val)

    fuzzy_risks = []
    for _, row in df.iterrows():
        try:
            sim = ctrl.ControlSystemSimulation(risk_ctrl)
            sim.input['returns'] = clamp(row['returns'], 0, 30)
            sim.input['expense'] = clamp(row['expense'], 0, 3)
            sim.input['fund_size'] = clamp(row['fund_size'], 0, 10000)
            sim.compute()
            fuzzy_risks.append(sim.output['risk'])
        except:
            fuzzy_risks.append(None)

    df['Fuzzy Risk Score'] = fuzzy_risks

    # --- Step 7: Categorize risk ---
    def label_risk(score):
        if score is None:
            return 'Unknown'
        elif score < 3.5:
            return 'Low'
        elif score < 7:
            return 'Medium'
        else:
            return 'High'

    df['Risk Category'] = df['Fuzzy Risk Score'].apply(label_risk)

    # --- Step 8: Recommend one fund from each risk category ---
    recommendations = {}
    for level in ['Low', 'Medium', 'High']:
        filtered = df[(df['Risk Category'] == level) & (df['Fuzzy Risk Score'].notna())]
        if not filtered.empty:
            best = filtered.sort_values(by='returns', ascending=False).iloc[0]
            recommendations[level] = best

    # --- Step 9: Ask for investment amount and calculate final returns ---
    try:
        amount = float(amount_input)
    except ValueError:
        print("Invalid input. Using default amount ₹100.")
        amount = 100

    print("\n Recommended Mutual Funds by Risk Category:")
    for level in ['Low', 'Medium', 'High']:
        if level in recommendations:
            rec = recommendations[level]
            final_amount = amount * ((1 + rec['returns'] / 100) ** years)
            print(f"\n Risk Level: {level}")
            print(f"→ Expected Return: {rec['returns']}%")
            print(f"→ Expense Ratio: {rec['expense']}")
            print(f"→ Fund Size (Cr): {rec['fund_size']}")
            print(f"→ Fuzzy Risk Score: {rec['Fuzzy Risk Score']:.2f}")
            print(f"Final Amount after {years} years: ₹{final_amount:,.2f}")
        else:
            print(f"\nNo valid fund found for {level} risk.")

    # --- Step 10: Save and preview ---
    df.to_csv("mutual_fund_risk_analysis.csv", index=False)

