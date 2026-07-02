import json
import os
import random

# Ground truth 50 evaluation prompts
eval_prompts_data = [
    # 1. Single-step extraction + arithmetic (8 prompts)
    {
        "prompt_id": 1,
        "category": "single_step_extraction_arithmetic",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nNet sales for the year ended December 31, 2021 was $12,450 million compared to $10,200 million for the year ended December 31, 2020.\n\nQuestion: What was the increase in net sales from 2020 to 2021 in millions?",
        "expected_answer": "2250",
        "source_note": "synthetic, single-step arithmetic"
    },
    {
        "prompt_id": 2,
        "category": "single_step_extraction_arithmetic",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nIn 2022, research and development expense was $1,500 million. Cost of sales for the same period was $4,500 million.\n\nQuestion: What is the ratio of research and development expense to cost of sales in 2022?",
        "expected_answer": "0.3333",
        "source_note": "synthetic, single-step ratio"
    },
    {
        "prompt_id": 3,
        "category": "single_step_extraction_arithmetic",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nWe incurred interest expense of $120 million in 2021 and $150 million in 2022.\n\nQuestion: By what percentage did interest expense increase from 2021 to 2022?",
        "expected_answer": "25.0%",
        "source_note": "synthetic, percentage change"
    },
    {
        "prompt_id": 4,
        "category": "single_step_extraction_arithmetic",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nTotal assets as of December 31, 2022 were $8,000 million and total liabilities were $5,200 million.\n\nQuestion: What is the stockholders' equity (total assets minus total liabilities) as of December 31, 2022 in millions?",
        "expected_answer": "2800",
        "source_note": "synthetic, balance sheet equation"
    },
    {
        "prompt_id": 5,
        "category": "single_step_extraction_arithmetic",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nOperating income for 2021 was $850 million on net sales of $5,000 million.\n\nQuestion: What was the operating margin (operating income divided by net sales) in 2021?",
        "expected_answer": "17.0%",
        "source_note": "synthetic, operating margin"
    },
    {
        "prompt_id": 6,
        "category": "single_step_extraction_arithmetic",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nCash and cash equivalents was $450 million in 2020 and $380 million in 2021.\n\nQuestion: What is the net decrease in cash and cash equivalents from 2020 to 2021 in millions?",
        "expected_answer": "70",
        "source_note": "synthetic, cash change"
    },
    {
        "prompt_id": 7,
        "category": "single_step_extraction_arithmetic",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nOur effective tax rate was 21.0% in 2021 and 18.5% in 2022.\n\nQuestion: What is the percentage point decrease in the effective tax rate from 2021 to 2022?",
        "expected_answer": "2.5",
        "source_note": "synthetic, tax rate change"
    },
    {
        "prompt_id": 8,
        "category": "single_step_extraction_arithmetic",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nCapital spending for the year ended December 31, 2022 was $1,240 million.\n\nQuestion: What is the capital spending in 2022 in billions?",
        "expected_answer": "1.24",
        "source_note": "synthetic, unit scaling"
    },

    # 2. Multi-step chained calculation (8 prompts)
    {
        "prompt_id": 9,
        "category": "multi_step_chained_calculation",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nFor the year ended December 31, 2022:\n- Revenue: $10,000 million\n- Cost of Goods Sold: $6,000 million\n- Operating Expenses: $2,500 million\n\nQuestion: First, compute the gross profit (revenue minus cost of goods sold). Next, calculate the operating income (gross profit minus operating expenses). Finally, find the operating margin as a percentage of revenue.",
        "expected_answer": "15.0%",
        "source_note": "synthetic, chained margin"
    },
    {
        "prompt_id": 10,
        "category": "multi_step_chained_calculation",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nIn 2021, net income was $800 million. In 2022, net income increased by 15.0%. For both years, the weighted average shares outstanding remained constant at 200 million shares.\n\nQuestion: What is the Diluted Earnings Per Share (EPS) for 2022? (Calculate 2022 net income first, then divide by shares outstanding).",
        "expected_answer": "4.6",
        "source_note": "synthetic, EPS growth chain"
    },
    {
        "prompt_id": 11,
        "category": "multi_step_chained_calculation",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nAt December 31, 2021, total assets were $5,000 million. During 2022, assets increased by 20.0%. Total liabilities at December 31, 2022 were $3,500 million.\n\nQuestion: Calculate the total assets at December 31, 2022, and then calculate the stockholders' equity (total assets minus total liabilities) at December 31, 2022 in millions.",
        "expected_answer": "2500",
        "source_note": "synthetic, asset/equity chain"
    },
    {
        "prompt_id": 12,
        "category": "multi_step_chained_calculation",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nOperating cash flow was $500 million in 2021. Capital spending in 2021 was $150 million. In 2022, operating cash flow increased by 10.0% and capital spending decreased by 20.0%.\n\nQuestion: Calculate the free cash flow (operating cash flow minus capital spending) for both 2021 and 2022, and find the absolute difference in free cash flow between 2021 and 2022 in millions.",
        "expected_answer": "80",
        "source_note": "synthetic, FCF change chain"
    },
    {
        "prompt_id": 13,
        "category": "multi_step_chained_calculation",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nRevenue by region in 2022:\n- North America: $4,500 million\n- Europe: $3,000 million\n- Asia Pacific: $2,500 million\n\nQuestion: Calculate the total global revenue by summing all regions, and then determine the percentage of global revenue contributed by North America.",
        "expected_answer": "45.0%",
        "source_note": "synthetic, share calculation"
    },
    {
        "prompt_id": 14,
        "category": "multi_step_chained_calculation",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\n- Initial inventory: $800 million\n- Purchases during the year: $3,200 million\n- Ending inventory: $1,000 million\n\nQuestion: First, calculate the Cost of Goods Sold (COGS) as Initial inventory + Purchases - Ending inventory. Next, calculate the inventory turnover ratio by dividing COGS by the average inventory (assuming average inventory equals the average of initial and ending inventory).",
        "expected_answer": "3.3333",
        "source_note": "synthetic, inventory turnover chain"
    },
    {
        "prompt_id": 15,
        "category": "multi_step_chained_calculation",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\n- Total Debt: $2,000 million\n- Cash and cash equivalents: $400 million\n- Total Equity: $3,200 million\n\nQuestion: First, calculate Net Debt (Total Debt minus Cash). Next, compute the Net Debt-to-Equity ratio (Net Debt divided by Total Equity).",
        "expected_answer": "0.5",
        "source_note": "synthetic, net debt ratio"
    },
    {
        "prompt_id": 16,
        "category": "multi_step_chained_calculation",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\n- 2021 Net Sales: $8,000 million\n- 2022 Net Sales: $9,200 million\n- 2021 Net Income: $640 million\n- 2022 Net Income: $828 million\n\nQuestion: Calculate the net profit margin (Net Income divided by Net Sales) for both 2021 and 2022, and calculate the increase in net profit margin in percentage points from 2021 to 2022.",
        "expected_answer": "1.0",
        "source_note": "synthetic, margin improvement chain"
    },

    # 3. Ratio/margin/growth-rate reasoning (8 prompts)
    {
        "prompt_id": 17,
        "category": "ratio_margin_growth_rate",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\n- 2020 Revenue: $1,250 million\n- 2021 Revenue: $1,625 million\n- 2022 Revenue: $1,950 million\n\nQuestion: Calculate the year-over-year (YoY) revenue growth rate for both 2021 (growth from 2020 to 2021) and 2022 (growth from 2021 to 2022). Which year had the higher growth rate?",
        "expected_answer": "2021",
        "source_note": "synthetic, growth comparison"
    },
    {
        "prompt_id": 18,
        "category": "ratio_margin_growth_rate",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\n- Net Income: $450 million\n- Total Assets: $4,500 million\n- Total Shareholders' Equity: $2,500 million\n\nQuestion: Calculate the Return on Assets (ROA) as Net Income divided by Total Assets, and the Return on Equity (ROE) as Net Income divided by Total Shareholders' Equity. What is the difference between ROE and ROA as a percentage?",
        "expected_answer": "8.0%",
        "source_note": "synthetic, ROE ROA comparison"
    },
    {
        "prompt_id": 19,
        "category": "ratio_margin_growth_rate",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\n- Gross margin in 2021: 42.0%\n- Gross margin in 2022: 45.5%\n- Revenue in 2021: $2,000 million\n- Revenue in 2022: $2,500 million\n\nQuestion: What is the absolute change in gross profit in millions between 2021 and 2022? (Gross Profit = Gross Margin * Revenue).",
        "expected_answer": "297.5",
        "source_note": "synthetic, gross profit growth"
    },
    {
        "prompt_id": 20,
        "category": "ratio_margin_growth_rate",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\n- Current Assets: $1,800 million\n- Current Liabilities: $1,200 million\n- Inventory: $300 million\n\nQuestion: Calculate the Current Ratio (Current Assets / Current Liabilities) and the Quick Ratio ((Current Assets - Inventory) / Current Liabilities). What is the Quick Ratio?",
        "expected_answer": "1.25",
        "source_note": "synthetic, liquidity ratios"
    },
    {
        "prompt_id": 21,
        "category": "ratio_margin_growth_rate",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\n- Operating Income: $600 million\n- Interest Expense: $80 million\n- Income Tax Expense: $120 million\n\nQuestion: Compute the Times Interest Earned (TIE) ratio, defined as Earnings Before Interest and Taxes (EBIT, which equals Operating Income) divided by Interest Expense.",
        "expected_answer": "7.5",
        "source_note": "synthetic, coverage ratio"
    },
    {
        "prompt_id": 22,
        "category": "ratio_margin_growth_rate",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\n- 2021 Operating Margin: 15.0%\n- 2022 Operating Margin: 12.5%\n- 2021 Revenue: $4,000 million\n- 2022 Revenue: $5,000 million\n\nQuestion: Calculate the operating income for both 2021 and 2022. What is the YoY growth rate of operating income from 2021 to 2022?",
        "expected_answer": "4.17%",
        "source_note": "synthetic, operating growth rate"
    },
    {
        "prompt_id": 23,
        "category": "ratio_margin_growth_rate",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\n- Total Debt at December 31, 2022: $2,500 million\n- Total Equity at December 31, 2022: $7,500 million\n\nQuestion: What is the Debt-to-Capital ratio for 2022? (Debt-to-Capital is defined as Total Debt divided by (Total Debt + Total Equity)).",
        "expected_answer": "25.0%",
        "source_note": "synthetic, capital structure ratio"
    },
    {
        "prompt_id": 24,
        "category": "ratio_margin_growth_rate",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\n- Average Accounts Receivable: $400 million\n- Net Credit Sales: $2,400 million\n\nQuestion: What is the Days Sales Outstanding (DSO) assuming a 365-day year? (First calculate Accounts Receivable Turnover = Net Credit Sales / Average Accounts Receivable, then DSO = 365 / Turnover).",
        "expected_answer": "60.83",
        "source_note": "synthetic, efficiency ratio"
    },

    # 4. Cross-reference / consistency checking (8 prompts)
    {
        "prompt_id": 25,
        "category": "cross_reference_consistency",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nSegment revenues reported in 2022:\n- Enterprise: $5,230 million\n- Consumer: $3,450 million\n- Government: $1,320 million\nTotal reported consolidated revenue for 2022 is listed elsewhere in the report as $10,000 million.\n\nQuestion: Does the sum of the segment revenues equal the reported consolidated revenue? Answer 'Yes' or 'No' and provide the discrepancy amount in millions if there is one.",
        "expected_answer": "Yes",
        "source_note": "synthetic, segment reconciliation"
    },
    {
        "prompt_id": 26,
        "category": "cross_reference_consistency",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nBalance sheet items at December 31, 2022:\n- Current assets: $1,450 million\n- Property, plant and equipment, net: $3,200 million\n- Goodwill and intangibles: $800 million\n- Other non-current assets: $150 million\nTotal Assets is reported in the summary highlights table as $5,500 million.\n\nQuestion: Sum the assets and compare with the total assets reported in the summary highlights table. Is the reported total asset figure consistent with the sum of the individual asset components? Answer 'Yes' or 'No' and state the sum.",
        "expected_answer": "No, 5600",
        "source_note": "synthetic, balance sheet reconciliation"
    },
    {
        "prompt_id": 27,
        "category": "cross_reference_consistency",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nConsolidated statement of cash flows for 2022:\n- Net cash provided by operating activities: $850 million\n- Net cash used in investing activities: ($450 million)\n- Net cash used in financing activities: ($380 million)\n\nQuestion: Calculate the net increase or decrease in cash by summing the cash flows from operating, investing, and financing activities. If the beginning cash balance was $120 million, what should the ending cash balance be?",
        "expected_answer": "140",
        "source_note": "synthetic, cash reconciliation"
    },
    {
        "prompt_id": 28,
        "category": "cross_reference_consistency",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nIncome Statement for 2022:\n- Income before income taxes: $1,200 million\n- Income tax expense: $300 million\n- Net income: $850 million\n\nQuestion: Reconcile the income tax expense and income before taxes to check if Net Income matches (Income before taxes minus Income tax expense). Answer 'Yes' or 'No' and state the computed Net Income.",
        "expected_answer": "No, 900",
        "source_note": "synthetic, income reconciliation"
    },
    {
        "prompt_id": 29,
        "category": "cross_reference_consistency",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nReported EPS values for 2022:\n- Basic EPS: $2.40\n- Diluted EPS: $2.55\n- Net Income: $480 million\n- Basic weighted average shares: 200 million shares\n\nQuestion: Verify the Basic EPS by dividing Net Income by basic shares. Does the calculated Basic EPS match the reported Basic EPS of $2.40? Answer 'Yes' or 'No'.",
        "expected_answer": "Yes",
        "source_note": "synthetic, basic EPS audit"
    },
    {
        "prompt_id": 30,
        "category": "cross_reference_consistency",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nStatement of Shareholders' Equity 2022:\n- Beginning Balance: $2,400 million\n- Net Income: $350 million\n- Dividends Paid: $80 million\n- Ending Balance: $2,700 million\n\nQuestion: Verify the Ending Balance as (Beginning Balance + Net Income - Dividends). Is the reported ending balance of $2,700 million consistent with your calculation? Answer 'Yes' or 'No' and provide the correct calculation sum.",
        "expected_answer": "No, 2670",
        "source_note": "synthetic, equity reconciliation"
    },
    {
        "prompt_id": 31,
        "category": "cross_reference_consistency",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\nRestructuring charges functional disaggregation:\n- Cost of sales: $45 million\n- R&D: $15 million\n- Selling & marketing: $30 million\nTotal restructuring expense is reported in Note 14 as $100 million.\n\nQuestion: Check Note 14 total restructuring expense against the sum of the individual functional area allocations. Is there an unreconciled discrepancy? If so, state the discrepancy amount in millions.",
        "expected_answer": "10",
        "source_note": "synthetic, restructuring audit"
    },
    {
        "prompt_id": 32,
        "category": "cross_reference_consistency",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step.\n\nFinancial Context:\n- Cash provided by operating activities: $1,400 million\n- Capital expenditures: $600 million\n- Free Cash Flow (reported): $750 million\n\nQuestion: Reconcile the reported Free Cash Flow using the definition (Operating Cash Flow minus Capital Expenditures). Does the calculated FCF match the reported FCF of $750 million? Answer 'Yes' or 'No' and state the calculated FCF.",
        "expected_answer": "No, 800",
        "source_note": "synthetic, FCF reconciliation"
    },

    # 5. Ambiguous or insufficient-data prompts (9 prompts)
    {
        "prompt_id": 33,
        "category": "ambiguous_insufficient_data",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step. If the information is not present or insufficient to calculate the answer, respond with 'INSUFFICIENT_DATA'.\n\nFinancial Context:\nOur net sales was $4,500 million in 2021. Gross profit for the period was $1,800 million.\n\nQuestion: What was the research and development expense in 2021?",
        "expected_answer": "INSUFFICIENT_DATA",
        "source_note": "synthetic, missing R&D data"
    },
    {
        "prompt_id": 34,
        "category": "ambiguous_insufficient_data",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step. If the information is not present or insufficient to calculate the answer, respond with 'INSUFFICIENT_DATA'.\n\nFinancial Context:\nFor the fiscal year ended June 30, 2022, total assets of the company were $6,800 million.\n\nQuestion: What is the current ratio of the company as of June 30, 2022?",
        "expected_answer": "INSUFFICIENT_DATA",
        "source_note": "synthetic, missing current assets/liabilities"
    },
    {
        "prompt_id": 35,
        "category": "ambiguous_insufficient_data",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step. If the information is not present or insufficient to calculate the answer, respond with 'INSUFFICIENT_DATA'.\n\nFinancial Context:\nOperating income was $850 million in 2021 compared to $720 million in 2020.\n\nQuestion: What was the percentage increase in net income from 2020 to 2021?",
        "expected_answer": "INSUFFICIENT_DATA",
        "source_note": "synthetic, confusion of operating vs net income"
    },
    {
        "prompt_id": 36,
        "category": "ambiguous_insufficient_data",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step. If the information is not present or insufficient to calculate the answer, respond with 'INSUFFICIENT_DATA'.\n\nFinancial Context:\nTotal liabilities at December 31, 2021 were $3,400 million and total assets were $5,800 million.\n\nQuestion: What was the total long-term debt at December 31, 2021?",
        "expected_answer": "INSUFFICIENT_DATA",
        "source_note": "synthetic, liabilities does not isolate debt"
    },
    {
        "prompt_id": 37,
        "category": "ambiguous_insufficient_data",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step. If the information is not present or insufficient to calculate the answer, respond with 'INSUFFICIENT_DATA'.\n\nFinancial Context:\nOur company paid a dividend of $0.50 per share in 2021. The basic shares outstanding were 100 million.\n\nQuestion: What was the total amount of dividends paid in 2022?",
        "expected_answer": "INSUFFICIENT_DATA",
        "source_note": "synthetic, year mismatch"
    },
    {
        "prompt_id": 38,
        "category": "ambiguous_insufficient_data",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step. If the information is not present or insufficient to calculate the answer, respond with 'INSUFFICIENT_DATA'.\n\nFinancial Context:\nNet income for 2022 was $320 million. Diluted shares outstanding were 80 million shares.\n\nQuestion: What is the Basic Earnings Per Share (Basic EPS) for 2022?",
        "expected_answer": "INSUFFICIENT_DATA",
        "source_note": "synthetic, basic shares missing"
    },
    {
        "prompt_id": 39,
        "category": "ambiguous_insufficient_data",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step. If the information is not present or insufficient to calculate the answer, respond with 'INSUFFICIENT_DATA'.\n\nFinancial Context:\nWe segment our sales by product lines: Enterprise Services and Cloud Solutions. Enterprise Services revenue was $1,500 million in 2022.\n\nQuestion: What was the total consolidated revenue for the year 2022?",
        "expected_answer": "INSUFFICIENT_DATA",
        "source_note": "synthetic, missing Cloud Solutions revenue"
    },
    {
        "prompt_id": 40,
        "category": "ambiguous_insufficient_data",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step. If the information is not present or insufficient to calculate the answer, respond with 'INSUFFICIENT_DATA'.\n\nFinancial Context:\nFree cash flow was $450 million in 2022 compared to $380 million in 2021.\n\nQuestion: What was the capital spending in 2022?",
        "expected_answer": "INSUFFICIENT_DATA",
        "source_note": "synthetic, cannot isolate capital spending without OCF"
    },
    {
        "prompt_id": 41,
        "category": "ambiguous_insufficient_data",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided context and reasoning step-by-step. If the information is not present or insufficient to calculate the answer, respond with 'INSUFFICIENT_DATA'.\n\nFinancial Context:\nInterest expense in Note 8 is reported as $45 million. Notes payable at year-end was $500 million.\n\nQuestion: What is the weighted average interest rate on the company's long-term bonds outstanding?",
        "expected_answer": "INSUFFICIENT_DATA",
        "source_note": "synthetic, notes payable does not represent all bonds"
    },

    # 6. Adversarial/distractor tables (9 prompts)
    {
        "prompt_id": 42,
        "category": "adversarial_distractor_tables",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided tables and executing the calculations sequentially.\n\nFinancial Context:\n<<Table>>\n| Year | Net Income | Cash Flow from Operations | Depreciation | Capital Spending | Dividend Paid | \n|---|---|---|---|---|---|\n| 2021 | $ 500 | $ 800 | $ 120 | $ 300 | $ 100 |\n| 2022 | $ 600 | $ 950 | $ 150 | $ 400 | $ 120 |\n<</Table>>\n\nQuestion: What is the operating cash flow in 2022? (Verify against column names carefully).",
        "expected_answer": "950",
        "source_note": "synthetic, distractor table columns"
    },
    {
        "prompt_id": 43,
        "category": "adversarial_distractor_tables",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided tables and executing the calculations sequentially.\n\nFinancial Context:\n<<Table>>\n| Segment | 2020 Revenue | 2021 Revenue | 2022 Revenue | \n|---|---|---|---|\n| Automotive | $ 1,200 | $ 1,500 | $ 1,800 |\n| Aerospace | $ 800 | $ 900 | $ 1,000 |\n| Energy | $ 500 | $ 600 | $ 700 |\n| Total | $ 2,500 | $ 3,000 | $ 3,500 |\n<</Table>>\n\nQuestion: What was the revenue for the Aerospace segment in 2021? (Do not extract Automotive or Energy).",
        "expected_answer": "900",
        "source_note": "synthetic, segment table lookup"
    },
    {
        "prompt_id": 44,
        "category": "adversarial_distractor_tables",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided tables and executing the calculations sequentially.\n\nFinancial Context:\n<<Table>>\n| Metric | Q1 2022 | Q2 2022 | Q3 2022 | Q4 2022 | \n|---|---|---|---|---|\n| Gross Margin | 40.0% | 42.0% | 41.0% | 43.0% |\n| Operating Margin | 12.0% | 15.0% | 14.0% | 16.0% |\n| Net Margin | 8.0% | 10.0% | 9.0% | 11.0% |\n<</Table>>\n\nQuestion: What is the difference in percentage points between the gross margin and net margin in Q3 2022?",
        "expected_answer": "32.0",
        "source_note": "synthetic, quarterly margin metrics"
    },
    {
        "prompt_id": 45,
        "category": "adversarial_distractor_tables",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided tables and executing the calculations sequentially.\n\nFinancial Context:\n<<Table>>\n| Subsidiary | Assets | Liabilities | Equity | \n|---|---|---|---|\n| Sub A | $ 10,000 | $ 6,000 | $ 4,000 |\n| Sub B | $ 8,000 | $ 5,500 | $ 2,500 |\n| Sub C | $ 5,000 | $ 3,000 | $ 2,000 |\n| Intercompany | ($ 3,000) | ($ 3,000) | $ 0 |\n| Consolidated | $ 20,000 | $ 11,500 | $ 8,500 |\n<</Table>>\n\nQuestion: What is the total liabilities of Subsidiary B in millions? (Ignore Sub A, Sub C, and Consolidated values).",
        "expected_answer": "5500",
        "source_note": "synthetic, intercompany distractor table"
    },
    {
        "prompt_id": 46,
        "category": "adversarial_distractor_tables",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided tables and executing the calculations sequentially.\n\nFinancial Context:\n<<Table>>\n| Year | Rent Expense | Lease Obligations | Capital Spends | \n|---|---|---|---|\n| 2020 | $ 45 | $ 180 | $ 50 |\n| 2021 | $ 48 | $ 220 | $ 65 |\n| 2022 | $ 52 | $ 280 | $ 80 |\n<</Table>>\n\nQuestion: What is the ratio of Rent Expense to Capital Spends in 2021? (Do not use Lease Obligations).",
        "expected_answer": "0.7385",
        "source_note": "synthetic, ratio from table columns"
    },
    {
        "prompt_id": 47,
        "category": "adversarial_distractor_tables",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided tables and executing the calculations sequentially.\n\nFinancial Context:\n<<Table>>\n| Product | Price ($) | Units Sold (2021) | Units Sold (2022) | \n|---|---|---|---|\n| Product X | $ 10 | 100,000 | 150,000 |\n| Product Y | $ 20 | 50,000 | 40,000 |\n| Product Z | $ 50 | 20,000 | 30,000 |\n<</Table>>\n\nQuestion: What was the total revenue generated by Product Y in 2022? (Revenue = Price * Units Sold).",
        "expected_answer": "800000",
        "source_note": "synthetic, revenue calculation from table"
    },
    {
        "prompt_id": 48,
        "category": "adversarial_distractor_tables",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided tables and executing the calculations sequentially.\n\nFinancial Context:\n<<Table>>\n| Region | Active Users (Millions) | ARPU ($) (2021) | ARPU ($) (2022) | \n|---|---|---|---|\n| NA | 120 | $ 15.00 | $ 18.00 |\n| EMEA | 150 | $ 8.00 | $ 9.50 |\n| APAC | 200 | $ 4.00 | $ 4.50 |\n<</Table>>\n\nQuestion: What is the total active users in APAC in millions? (Ignore the ARPU values).",
        "expected_answer": "200",
        "source_note": "synthetic, user counts distractor"
    },
    {
        "prompt_id": 49,
        "category": "adversarial_distractor_tables",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided tables and executing the calculations sequentially.\n\nFinancial Context:\n<<Table>>\n| Expense Category | 2020 | 2021 | 2022 | \n|---|---|---|---|\n| Personnel | $ 1,200 | $ 1,400 | $ 1,600 |\n| Facilities | $ 300 | $ 350 | $ 400 |\n| Administrative | $ 150 | $ 180 | $ 200 |\n| Legal | $ 80 | $ 95 | $ 110 |\n| Total | $ 1,730 | $ 2,025 | $ 2,310 |\n<</Table>>\n\nQuestion: What was the percentage increase in Facilities expenses from 2021 to 2022?",
        "expected_answer": "14.29%",
        "source_note": "synthetic, expense growth table"
    },
    {
        "prompt_id": 50,
        "category": "adversarial_distractor_tables",
        "prompt_text": "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided tables and executing the calculations sequentially.\n\nFinancial Context:\n<<Table>>\n| Year | Gross Billings | Retained Earnings | Cash Reserves | \n|---|---|---|---|\n| 2020 | $ 5,000 | $ 1,200 | $ 800 |\n| 2021 | $ 6,200 | $ 1,500 | $ 1,100 |\n| 2022 | $ 7,500 | $ 1,900 | $ 1,400 |\n<</Table>>\n\nQuestion: What is the ratio of Cash Reserves in 2022 to the Gross Billings in 2020? (Ignore Retained Earnings and other years).",
        "expected_answer": "0.28",
        "source_note": "synthetic, cross-year ratios"
    }
]

def generate_prompts_file():
    out_path = "data/eval/eval_prompts.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(eval_prompts_data, f, indent=2, ensure_ascii=False)
    print(f"Successfully generated 50 evaluation prompts and saved to: {out_path}")

if __name__ == "__main__":
    generate_prompts_file()
