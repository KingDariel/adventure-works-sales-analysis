import pandas as pd
import numpy as np

# Load the data
file_path = '/home/ubuntu/upload/jamiessl.xlsx'
# The data seems to have some empty columns and rows at the top. 
# Based on the preview, the actual headers start around row 1, but let's read it carefully.
df = pd.read_excel(file_path, sheet_name='Summary')

# Clean up the dataframe
# The preview shows headers like 'Product ID', 'Product Category', etc.
# Let's find the row where 'Product ID' is located.
header_row = 0
for i, row in df.iterrows():
    if 'Product ID' in row.values:
        header_row = i
        break

# Re-read with correct header
df = pd.read_excel(file_path, sheet_name='Summary', header=header_row)

# Remove empty columns (Unnamed)
df = df.loc[:, ~df.columns.str.contains('^Unnamed')]

# Convert Order Date to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Extract Month and Year if they are missing or incorrect
df['Month'] = df['Order Date'].dt.month_name()
df['Year'] = df['Order Date'].dt.year

# 1. Primary Sales Comparison
# Total Sales = Retail Price * Order Quantity
df['Total (Before Tax)'] = df['Retail Price'] * df['Order Quantity']

q1_2022 = df[(df['Year'] == 2022) & (df['Order Date'].dt.month.isin([1, 2, 3]))]
q1_2023 = df[(df['Year'] == 2023) & (df['Order Date'].dt.month.isin([1, 2, 3]))]

total_sales_2022 = q1_2022['Total (Before Tax)'].sum()
total_sales_2023 = q1_2023['Total (Before Tax)'].sum()
percentage_increase = ((total_sales_2023 - total_sales_2022) / total_sales_2022) * 100

# 2. Monthly Breakdown
months = ['January', 'February', 'March']
monthly_2022 = q1_2022.groupby('Month')['Total (Before Tax)'].sum().reindex(months)
monthly_2023 = q1_2023.groupby('Month')['Total (Before Tax)'].sum().reindex(months)
monthly_diff = ((monthly_2023 - monthly_2022) / monthly_2022) * 100

# 3. Data Processing & Tax Compliance
# Threshold £2,000 -> 5% tax
df['Tax Due'] = df['Total (Before Tax)'].apply(lambda x: x * 0.05 if x > 2000 else 0)
df['Order Total'] = df['Total (Before Tax)'] + df['Tax Due']

# 4. Data Organization
# Proper Case for Product Names
df['Product Name'] = df['Product Name'].str.title()

# Chronological Organization
df_sorted = df.sort_values(by='Order Date')

# Save the processed data to a new Excel file
output_file = 'adventure_works_processed.xlsx'
df_sorted.to_excel(output_file, index=False)

# Print results for the report
print("--- Primary Sales Comparison ---")
print(f"Total Sales Q1 2022: £{total_sales_2022:,.2f}")
print(f"Total Sales Q1 2023: £{total_sales_2023:,.2f}")
print(f"Percentage Increase: {percentage_increase:.2f}%")

print("\n--- Monthly Breakdown ---")
monthly_report = pd.DataFrame({
    '2022 Sales': monthly_2022,
    '2023 Sales': monthly_2023,
    '% Difference': monthly_diff
})
print(monthly_report)

print("\n--- Tax Compliance (Sample of orders > £2,000) ---")
tax_orders = df[df['Total (Before Tax)'] > 2000][['Order ID', 'Product Name', 'Total (Before Tax)', 'Tax Due']].head(10)
print(tax_orders)

# Summary for README
with open('analysis_results.txt', 'w') as f:
    f.write(f"Q1 2022 Total: {total_sales_2022}\n")
    f.write(f"Q1 2023 Total: {total_sales_2023}\n")
    f.write(f"Increase: {percentage_increase}\n")
    f.write("\nMonthly Breakdown:\n")
    f.write(monthly_report.to_string())
    f.write("\n\nTax Compliance Sample:\n")
    f.write(tax_orders.to_string())
