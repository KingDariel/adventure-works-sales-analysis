# Adventure Works Sales Analysis: Q1 2022 vs. Q1 2023 & Tax Compliance

## Project Overview

This project addresses a real-world business scenario for Adventure Works, focusing on analyzing sales figures for the first quarter of 2022 and 2023, performing a detailed monthly breakdown, and implementing tax compliance calculations. The objective is to provide Jamie, a data analyst at Adventure Works, with a comprehensive Excel worksheet and insights to present to management.

## Case Study Scenario

Jamie needs to prepare an Excel worksheet that presents sales figures for Q1 (January, February, March) of the current year (2023) and compares them to the same period in the previous year (2022). Additionally, she needs to calculate tax implications for individual orders based on a £2,000 threshold and ensure consistent data formatting and organization for effective reporting.

## Solution Approach

This solution leverages Python with the `pandas` library to perform data loading, cleaning, transformation, and analysis. The steps taken are as follows:

1.  **Data Loading and Cleaning**: The provided Excel file (`jamiessl.xlsx`) was loaded, and necessary cleaning steps were applied to correctly identify headers and remove extraneous columns.
2.  **Date Processing**: Order dates were converted to datetime objects, and month and year components were extracted for granular analysis.
3.  **Sales Calculation**: The total value of each individual order (Retail Price × Quantity) was calculated.
4.  **Primary Sales Comparison**: Total sales for Q1 2022 and Q1 2023 were calculated, along with the percentage increase between these periods.
5.  **Monthly Breakdown**: Total sales for January, February, and March in both 2022 and 2023 were determined, and the percentage difference for each month was computed.
6.  **Tax Compliance**: A 5% tax was applied to orders exceeding a £2,000 threshold, and the total tax due for each order was calculated.
7.  **Data Organization**: Product names were formatted to Proper Case, and the dataset was chronologically organized by Order Date.
8.  **Output Generation**: The processed data, including all calculations and formatting, was saved to a new Excel file (`adventure_works_processed.xlsx`). Key analysis results were also printed for immediate review and inclusion in this README.

## Technical Implementation

### Libraries Used

*   **pandas**: Essential for data manipulation, analysis, and Excel file handling.
*   **numpy**: Used for numerical operations.

### Key Calculations and Logic

#### 1. Primary Sales Comparison

*   **Total Sales (Before Tax)**: `Retail Price * Order Quantity`
*   **Q1 Sales Aggregation**: Sum of `Total (Before Tax)` for orders in January, February, and March of the respective year.
*   **Percentage Increase**: `((Total Sales Q1 2023 - Total Sales Q1 2022) / Total Sales Q1 2022) * 100`

#### 2. Monthly Breakdown

*   Similar aggregation as above, but grouped by month.
*   **Percentage Difference**: `((Monthly Sales 2023 - Monthly Sales 2022) / Monthly Sales 2022) * 100`

#### 3. Data Processing & Tax Compliance

*   **Tax Due Logic**: 
    ```python
    if Total_Before_Tax > 2000:
        Tax_Due = Total_Before_Tax * 0.05
    else:
        Tax_Due = 0
    ```
*   **Order Total**: `Total (Before Tax) + Tax Due`

#### 4. Data Organization

*   **Product Name Formatting**: `Product Name.str.title()` (converts to Proper Case).
*   **Chronological Sorting**: `df.sort_values(by='Order Date')`.

## Analysis Results

### Primary Sales Comparison

*   **Total Sales Q1 2022**: £316,600.00
*   **Total Sales Q1 2023**: £435,100.00
*   **Percentage Increase**: 37.43%

### Monthly Breakdown

| Month    | 2022 Sales | 2023 Sales | % Difference |
|:---------|-----------:|-----------:|-------------:|
| January  |   97300.00 |  137600.00 |        41.42 |
| February |  108600.00 |  139500.00 |        28.45 |
| March    |  110700.00 |  158000.00 |        42.73 |

### Tax Compliance (Sample of orders > £2,000)

| Order ID | Product Name       | Total (Before Tax) | Tax Due |
|:---------|:-------------------|-------------------:|--------:|
| 2001     | Trailblazer 1000   |               2400 |   120.0 |
| 2003     | Speedmaster 1000   |               5400 |   270.0 |
| 2004     | Speedmaster 2000   |               2100 |   105.0 |
| 2005     | Explorer 1000      |               2600 |   130.0 |
| 2007     | Gravitymaster 1000 |               4400 |   220.0 |
| 2008     | Gravitymaster 2000 |               2500 |   125.0 |
| 2021     | Pathfinder 1000    |               2200 |   110.0 |
| 2023     | Voyager 1000       |               5100 |   255.0 |
| 2025     | Adventurer 1000    |               3000 |   150.0 |
| 2027     | Enduromaster 1000  |               4600 |   230.0 |

## How to Replicate

To run this analysis:

1.  Ensure you have Python installed with `pandas` and `numpy`.
2.  Place the `jamiessl.xlsx` file in the same directory as the Python script (`adventure_works_analysis.py`).
3.  Execute the script from your terminal:
    ```bash
    python3 adventure_works_analysis.py
    ```
4.  The `adventure_works_processed.xlsx` file, containing the analyzed data, will be generated in the same directory.

## Conclusion

This project provides a clear and structured approach to solving a common business data analysis problem. It demonstrates proficiency in data manipulation, conditional logic application, and report generation, all crucial skills for a data analyst. The insights derived can directly support management in understanding sales performance and ensuring tax compliance.
