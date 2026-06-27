
# # Stock Future value .py
# # === 7. Plot predictions ===
# print(f"Predicted 'Open' prices for next {steps_ahead} days:")
# print(predicted_values)

# plt.plot(range(1, steps_ahead + 1), predicted_values, marker='o', label='Predicted Open Prices')
# plt.title(f"Predicted Open Prices for {ticker}")
# plt.xlabel("Days Ahead")
# plt.ylabel("Price")
# plt.grid(True)
# plt.legend()
# plt.show()




# # Minimum_risk_and_Optimum_risk .py
#  # Plot Efficient Frontier
#     plt.figure(figsize=(10, 6))
#     scatter = plt.scatter(volatilities_list, returns_list, c=sharpe_ratios, cmap='viridis', s=10)
#     plt.colorbar(scatter, label='Sharpe Ratio')
#     plt.title('Efficient Frontier with Minimum and Optimum Risk Portfolios')
#     plt.xlabel('Volatility (Risk)')
#     plt.ylabel('Expected Return')

#     # Minimum-risk portfolio (red star)
#     plt.scatter(volatilities_list[min_vol_idx], returns_list[min_vol_idx],
#                 color='red', marker='*', s=200, label='Minimum Risk Portfolio')

#     # Optimum-risk portfolio (green star)
#     plt.scatter(volatilities_list[max_sharpe_idx], returns_list[max_sharpe_idx],
#                 color='green', marker='*', s=200, label='Optimum Risk Portfolio')

#     plt.legend()
#     plt.grid(True)
#     plt.tight_layout()
#     plt.show()



## dumping data to text file

    # with open("risk_report.txt", "a") as f:
    #     f.write("Expected Annual Returns:\n")
    #     for stock, ret in annual_returns.items():
    #         f.write(f"{stock}: {ret:.4f}\n")
    
    
    # with open("risk_report.txt", "a") as f:
    #     f.write("Covariance Matrix:\n")
    #     f.write(str(cov_matrix))
    #     f.write("\n\n")
    #     f.write("Correlation Matrix:\n")
    #     f.write(str(returns_df.corr()))
    #     f.write("\n\n" + "="*100 + "\n\n")