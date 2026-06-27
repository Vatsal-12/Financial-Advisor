import numpy as np
import pandas as pd
import skfuzzy as fuzz
from skfuzzy import control as ctrl

def bond(am):
    # Load the bond yield data
    df = pd.read_csv("yields.csv")

    # Focus on 5Y and 10Y bonds for India and US
    bond_columns = ['IN05', 'IN10', 'US05', 'US10']
    df = df[['time'] + bond_columns].dropna()

    # Convert UNIX time to datetime
    df['date'] = pd.to_datetime(df['time'], unit='ms')

    # Reshape data for analysis
    df_long = df.melt(id_vars=['date'], value_vars=bond_columns, var_name='Bond', value_name='Yield')
    df_long['Country'] = df_long['Bond'].str[:2]
    df_long['Duration'] = df_long['Bond'].str[2:].astype(int)

    # Define fuzzy variables
    yield_input = ctrl.Antecedent(np.arange(0, 15.1, 0.1), 'yield')
    duration_input = ctrl.Antecedent(np.array([5, 10]), 'duration')
    risk_output = ctrl.Consequent(np.arange(0, 11, 0.1), 'risk')

    # Define membership functions for yield
    yield_input['low'] = fuzz.trimf(yield_input.universe, [0, 0, 5])
    yield_input['medium'] = fuzz.trimf(yield_input.universe, [3, 6, 9])
    yield_input['high'] = fuzz.trimf(yield_input.universe, [7, 12, 15])

    # Define membership functions for duration
    duration_input['short'] = fuzz.trimf(duration_input.universe, [5, 5, 7])
    duration_input['long'] = fuzz.trimf(duration_input.universe, [8, 10, 10])

    # Define membership functions for risk
    risk_output['low'] = fuzz.trimf(risk_output.universe, [0, 0, 4])
    risk_output['medium'] = fuzz.trimf(risk_output.universe, [3, 5, 7])
    risk_output['high'] = fuzz.trimf(risk_output.universe, [6, 10, 10])

    # Define fuzzy rules
    rules = [
        ctrl.Rule(yield_input['low'] & duration_input['short'], risk_output['low']),
        ctrl.Rule(yield_input['medium'] & duration_input['short'], risk_output['medium']),
        ctrl.Rule(yield_input['high'] & duration_input['short'], risk_output['high']),
        ctrl.Rule(yield_input['low'] & duration_input['long'], risk_output['medium']),
        ctrl.Rule(yield_input['medium'] & duration_input['long'], risk_output['high']),
        ctrl.Rule(yield_input['high'] & duration_input['long'], risk_output['high']),
    ]

    # Create control system
    risk_ctrl = ctrl.ControlSystem(rules)

    # Compute fuzzy risk for each row
    risk_scores = []
    categories = []
    expected_returns = []

    for _, row in df_long.iterrows():
        sim = ctrl.ControlSystemSimulation(risk_ctrl)
        try:
            sim.input['yield'] = row['Yield']
            sim.input['duration'] = row['Duration']
            sim.compute()
            score = sim.output['risk']
        except Exception:
            score = np.nan

        # Categorize risk
        if np.isnan(score):
            category = 'Unknown'
            return_pct = np.nan
        elif score < 4:
            category = 'Low'
            return_pct = 3
        elif score < 7:
            category = 'Medium'
            return_pct = 5
        else:
            category = 'High'
            return_pct = 8

        risk_scores.append(score)
        categories.append(category)
        expected_returns.append(return_pct)

    df_long['Fuzzy Risk Score'] = risk_scores
    df_long['Risk Category'] = categories
    df_long['Expected Return (%)'] = expected_returns

    # Print full fuzzy risk scores table
    print("\nFuzzy Risk Evaluation:")
    print(df_long[['date', 'Country', 'Duration', 'Yield', 'Fuzzy Risk Score', 'Risk Category', 'Expected Return (%)']].head(20))

    # Compute average fuzzy risk per country
    summary = df_long.groupby('Country')[['Fuzzy Risk Score']].mean()
    summary['Risk Category'] = summary['Fuzzy Risk Score'].apply(
        lambda x: 'Low' if x < 4 else 'Medium' if x < 7 else 'High'
    )

    # Ask user for investment amount
    try:
        amount = float(am)
    except ValueError:
        amount = 100000.0
        print("Invalid input. Defaulting to ₹100000.")

    # Fetch average risk scores
    india_risk = summary.loc['IN', 'Fuzzy Risk Score']
    us_risk = summary.loc['US', 'Fuzzy Risk Score']

    # Display average risks
    print(f"\nAverage Fuzzy Risk Score:")
    print(f"India Bonds: {india_risk:.2f} ({summary.loc['IN', 'Risk Category']})")
    print(f"US Bonds: {us_risk:.2f} ({summary.loc['US', 'Risk Category']})")

    # Simulate return based on risk score
    def projected_return(amount, risk_score):
        if risk_score < 4:
            return amount * 1.03
        elif risk_score < 7:
            return amount * 1.05
        else:
            return amount * 1.08

    india_return = projected_return(amount, india_risk)
    us_return = projected_return(amount, us_risk)

    # Print projected returns
    print(f"\nProjected Return After 1 Year:")
    print(f"India Bonds: ₹{india_return:,.2f}")
    print(f"US Bonds: ₹{us_return:,.2f}")

    # Suggest investment
    if india_risk < us_risk:
        print("\nInvest in **India Bonds** for lower risk.")
    elif us_risk < india_risk:
        print("\nInvest in **US Bonds** for lower risk.")
    else:
        print("\nRisk is similar. Consider diversification or return potential.")
