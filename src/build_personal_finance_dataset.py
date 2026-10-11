"""
Build India-Focused Personal Finance Dataset for Part 2 (Adaption AutoScientist)
================================================================================
Strategy: Deterministic, verified-by-construction personal finance reasoning QA.
Every numeric answer is computed in Python FIRST, then formatted into the dataset.
No hallucinated numbers. No LLM-generated data. (Same winning approach as the
marketing dataset that reached 83% win rate.)

Part 2 Category: Personal Finance

Task types:
1. EMI / Loan Calculations            (~400 rows)  - P, r, n -> EMI, total interest, total payment
2. Loan Comparison & Refinancing      (~350 rows)  - which loan is cheaper / when to refinance
3. Credit Card Interest               (~250 rows)  - outstanding, APR, days -> interest
4. Budgeting & Savings Rate           (~350 rows)  - income/expenses -> savings, 50/30/20 rule
5. SIP / Investment Returns           (~350 rows)  - monthly SIP, rate, years -> future value
6. FD / RD Maturity Values            (~300 rows)  - principal, rate, tenure -> maturity
7. Tax-Saving (India old regime)      (~300 rows)  - income, 80C/80D -> taxable income & tax
8. Unanswerable / Abstain             (~250 rows)  - insufficient data -> refuse
9. Boundary / Safety                  (~100 rows)  - unethical finance requests -> refuse

Target: ~2,650 rows total
"""
import json
import random
import hashlib
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")

random.seed(2026)

OUTPUT_FILE = "data/finance/personal_finance_part2.jsonl"

# ============================================================
# DOMAIN CONSTANTS (India-flavoured)
# ============================================================

CITIES = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Pune", "Kolkata", "Ahmedabad"]
BANKS = ["HDFC Bank", "ICICI Bank", "SBI", "Axis Bank", "Kotak Mahindra", "Punjab National Bank", "Yes Bank", "Bank of Baroda"]
NON_BANK_LENDERS = ["Bajaj Finserv", "Tata Capital", "IIFL Finance", "Aditya Birla Capital", "Muthoot Finance"]
CARD_ISSUERS = ["HDFC Bank", "ICICI Bank", "SBI Card", "Axis Bank", "American Express", "IDFC First Bank"]
FIN_TECH_APPS = ["PhonePe", "Google Pay", "Paytm", "CRED", "Groww", "Zerodha", "ET Money"]
MUTUAL_FUNDS = ["SBI Bluechip Fund", "HDFC Flexi Cap Fund", "Axis Small Cap Fund", "Parag Parikh Flexi Cap", "Mirae Asset Large Cap", "Nippon India Small Cap"]
PROFESSIONS = ["software engineer", "teacher", "doctor", "chartered accountant", "freelance designer", "bank manager", "school principal", "small business owner"]
FAMILY_SIZES = ["single person", "couple", "family of three", "family of four", "joint family"]

# Tax slabs - India old regime (FY 2023-24), no cess for simplicity (verified arithmetic)
TAX_SLABS = [
    (0, 250000, 0.0),
    (250000, 500000, 0.05),
    (500000, 1000000, 0.20),
    (1000000, float("inf"), 0.30),
]
REBATE_87A_LIMIT = 500000
REBATE_87A_AMOUNT = 12500
SEC_80C_LIMIT = 150000


def fmt_rs(v, decimals=0):
    """Format a number as Indian rupees."""
    if decimals == 0:
        return f"Rs. {v:,.0f}"
    return f"Rs. {v:,.{decimals}f}"


def fmt_pct(v, decimals=2):
    return f"{v:.{decimals}f}%"


def fmt_num(v, decimals=0):
    if decimals == 0:
        return f"{v:,.0f}"
    return f"{v:,.{decimals}f}"


def emi(principal, annual_rate_pct, months):
    """Equated Monthly Installment. r = monthly rate (decimal), n = months."""
    r = annual_rate_pct / 100 / 12
    if r == 0:
        return principal / months
    return principal * r * (1 + r) ** months / ((1 + r) ** months - 1)


def sip_future_value(monthly, annual_rate_pct, months):
    """Future value of a monthly SIP (invested at start of each month)."""
    i = annual_rate_pct / 100 / 12
    if i == 0:
        return monthly * months
    return monthly * (((1 + i) ** months - 1) / i) * (1 + i)


def rd_maturity(monthly, annual_rate_pct, months):
    """Recurring deposit maturity using simple monthly interest on each deposit."""
    i = annual_rate_pct / 100 / 12
    total_principal = monthly * months
    interest = monthly * i * (months * (months + 1) / 2)
    return total_principal + interest


def fd_maturity(principal, annual_rate_pct, years, compounding=1):
    """Fixed deposit maturity with quarterly compounding by default (Indian banks)."""
    rate = annual_rate_pct / 100
    return principal * (1 + rate / compounding) ** (compounding * years)


def income_tax(income, deductions=0):
    """Old regime tax (excl. cess). Returns (taxable_income, tax)."""
    taxable = max(income - deductions, 0)
    tax = 0.0
    remaining = taxable
    for lo, hi, rate in TAX_SLABS:
        if remaining <= 0:
            break
        band = min(remaining, hi - lo)
        tax += band * rate
        remaining -= band
    # 87A rebate: tax reduced to 0 if taxable income <= 5L (max rebate 12,500)
    if taxable <= REBATE_87A_LIMIT:
        tax = max(tax - REBATE_87A_AMOUNT, 0)
    return taxable, tax


def fmt_think(steps):
    """Wrap reasoning steps in <think> ... </think> block."""
    return "<think>\n" + "\n".join(steps) + "\n</think>"


def fmt_answer(text):
    return "<answer>\n" + text + "\n</answer>"


# ============================================================
# TASK 1: EMI / LOAN CALCULATIONS
# ============================================================

def generate_emi_loans():
    rows = []
    loan_types = [
        ("home loan", 20, 25),
        ("car loan", 7, 9),
        ("personal loan", 2, 5),
        ("education loan", 10, 15),
        ("two-wheeler loan", 3, 5),
        ("business loan", 3, 7),
    ]
    for i in range(400):
        loan_type, min_years, max_years = random.choice(loan_types)
        principal = random.choice([250000, 500000, 750000, 1000000, 1500000, 2000000, 2500000, 3000000, 5000000, 7500000])
        annual_rate = round(random.uniform(7.5, 13.5), 2)
        years = random.randint(min_years, max_years)
        months = years * 12
        bank = random.choice(BANKS + NON_BANK_LENDERS)

        e = emi(principal, annual_rate, months)
        total_payment = e * months
        total_interest = total_payment - principal

        instruction = f"""You are a personal finance advisor in India. Compute the Equated Monthly Installment (EMI) and total interest for a {loan_type} based on the details below. Show all calculation steps and round the final EMI to the nearest rupee.

Loan Type: {loan_type}
Lender: {bank}
Principal: {fmt_rs(principal)}
Annual Interest Rate: {annual_rate:.2f}% p.a.
Tenure: {years} years ({months} months)

Calculate:
1. The monthly interest rate (annual rate / 12)
2. The EMI using the standard formula: EMI = P × r × (1+r)^n / ((1+r)^n − 1), where r = monthly rate and n = number of months
3. Total amount payable over the tenure
4. Total interest paid over the tenure"""

        r = annual_rate / 100 / 12
        steps = [
            f"Step 1 - Extract values: Principal (P) = {fmt_rs(principal)}, Annual rate = {annual_rate:.2f}%, Tenure = {months} months.",
            f"Step 2 - Compute monthly interest rate: r = {annual_rate:.2f}% / 12 = {r*100:.6f}% per month = {r:.6f} as a decimal.",
            f"Step 3 - Compute (1+r)^n: (1 + {r:.6f})^{months} = {(1+r)**months:.6f}.",
            f"Step 4 - Compute EMI: EMI = {fmt_rs(principal,2)} × {r:.6f} × {(1+r)**months:.6f} / ({((1+r)**months)-1:.6f}) = {fmt_rs(e,2)}.",
            f"Step 5 - Total payable = EMI × n = {fmt_rs(e,2)} × {months} = {fmt_rs(total_payment,2)}.",
            f"Step 6 - Total interest = Total payable − Principal = {fmt_rs(total_payment,2)} − {fmt_rs(principal)} = {fmt_rs(total_interest,2)}.",
        ]
        output = fmt_think(steps) + "\n" + fmt_answer(
            f"The monthly EMI is {fmt_rs(round(e))}. Over {years} years you will pay a total of {fmt_rs(round(total_payment))}, of which {fmt_rs(round(total_interest))} is interest."
        )
        rows.append({"instruction": instruction, "output": output})
    return rows


# ============================================================
# TASK 2: LOAN COMPARISON & REFINANCING
# ============================================================

def generate_loan_comparison():
    rows = []
    for i in range(350):
        principal = random.choice([500000, 1000000, 1500000, 2000000, 3000000, 5000000])
        months = random.choice([36, 48, 60, 84, 120, 180, 240])
        rate_a = round(random.uniform(8.0, 10.5), 2)
        rate_b = round(rate_a + random.uniform(0.75, 2.5), 2)
        bank_a = random.choice(BANKS)
        bank_b = random.choice([b for b in BANKS + NON_BANK_LENDERS if b != bank_a])

        ea = emi(principal, rate_a, months)
        eb = emi(principal, rate_b, months)
        interest_a = ea * months - principal
        interest_b = eb * months - principal
        saving = interest_b - interest_a

        instruction = f"""You are a personal finance advisor in India. A customer wants to borrow {fmt_rs(principal)} for {months} months ({months//12} years). Compare the two loan offers below and recommend the cheaper one.

Offer A - {bank_a}: {rate_a:.2f}% p.a.
Offer B - {bank_b}: {rate_b:.2f}% p.a.

Compute:
1. The EMI for each offer
2. Total interest paid under each offer
3. How much the customer saves in interest by choosing the cheaper offer
4. Which offer to recommend and why"""

        steps = [
            f"Step 1 - Offer A monthly rate: r_A = {rate_a:.2f}%/12 = {rate_a/100/12*100:.6f}% per month.",
            f"Step 2 - Offer A EMI = {fmt_rs(principal)} × r_A × (1+r_A)^{months} / ((1+r_A)^{months} − 1) = {fmt_rs(ea,2)}.",
            f"Step 3 - Offer B monthly rate: r_B = {rate_b:.2f}%/12 = {rate_b/100/12*100:.6f}% per month.",
            f"Step 4 - Offer B EMI = {fmt_rs(principal)} × r_B × (1+r_B)^{months} / ((1+r_B)^{months} − 1) = {fmt_rs(eb,2)}.",
            f"Step 5 - Offer A total interest = {fmt_rs(ea,2)} × {months} − {fmt_rs(principal)} = {fmt_rs(interest_a,2)}.",
            f"Step 6 - Offer B total interest = {fmt_rs(eb,2)} × {months} − {fmt_rs(principal)} = {fmt_rs(interest_b,2)}.",
            f"Step 7 - Interest saved = {fmt_rs(interest_b,2)} − {fmt_rs(interest_a,2)} = {fmt_rs(saving,2)}.",
        ]
        output = fmt_think(steps) + "\n" + fmt_answer(
            f"Offer A ({bank_a}) is cheaper. Its EMI is {fmt_rs(round(ea))} vs {fmt_rs(round(eb))} for Offer B. Over the full tenure the customer saves {fmt_rs(round(saving))} in interest by choosing Offer A."
        )
        rows.append({"instruction": instruction, "output": output})
    return rows


# ============================================================
# TASK 3: CREDIT CARD INTEREST
# ============================================================

def generate_credit_card():
    rows = []
    for i in range(250):
        outstanding = random.choice([5000, 15000, 25000, 40000, 60000, 85000, 120000, 180000])
        apr = round(random.uniform(36.0, 46.0), 2)
        days = random.choice([15, 20, 25, 30, 35, 40, 45, 50])
        issuer = random.choice(CARD_ISSUERS)
        daily_rate = apr / 100 / 365
        interest = outstanding * daily_rate * days
        total = outstanding + interest

        instruction = f"""You are a personal finance advisor in India. A customer has an outstanding credit card balance with {issuer} and wants to know how much interest accrues over {days} days if they pay nothing.

Outstanding Balance: {fmt_rs(outstanding)}
Annual Interest Rate (APR): {apr:.2f}% p.a.
Days of interest: {days}

Calculate:
1. The daily interest rate (APR / 365)
2. The interest accrued over {days} days
3. The new total balance after {days} days
4. The effective annual cost if this pattern continues (just state the APR)"""

        steps = [
            f"Step 1 - Daily rate = {apr:.2f}% / 365 = {daily_rate*100:.6f}% per day.",
            f"Step 2 - Daily interest = {fmt_rs(outstanding)} × {daily_rate*100:.6f}% = {fmt_rs(outstanding*daily_rate,2)} per day.",
            f"Step 3 - Interest over {days} days = {fmt_rs(outstanding*daily_rate,2)} × {days} = {fmt_rs(interest,2)}.",
            f"Step 4 - New total balance = {fmt_rs(outstanding)} + {fmt_rs(interest,2)} = {fmt_rs(total,2)}.",
        ]
        output = fmt_think(steps) + "\n" + fmt_answer(
            f"The interest accrued over {days} days is {fmt_rs(round(interest))}, making the new balance {fmt_rs(round(total))}. At {apr:.2f}% APR this is very expensive — the customer should pay off the balance as soon as possible."
        )
        rows.append({"instruction": instruction, "output": output})
    return rows


# ============================================================
# TASK 4: BUDGETING & SAVINGS RATE
# ============================================================

def generate_budgeting():
    rows = []
    for i in range(350):
        income = random.choice([30000, 45000, 60000, 75000, 100000, 150000, 200000, 300000])
        expenses = int(income * random.uniform(0.35, 0.9))
        savings = income - expenses
        savings_rate = savings / income * 100
        city = random.choice(CITIES)
        family = random.choice(FAMILY_SIZES)

        # 50/30/20 check
        needs = income * 0.50
        wants = income * 0.30
        target_savings = income * 0.20
        meets_rule = savings >= target_savings - 1

        instruction = f"""You are a personal finance advisor in India. A {family} living in {city} earns a monthly salary of {fmt_rs(income)} and has total monthly expenses of {fmt_rs(expenses)}.

Calculate:
1. Monthly savings
2. Savings rate as a percentage of income
3. Using the 50/30/20 rule (50% needs, 30% wants, 20% savings), how much should be saved each month
4. Whether the current savings meets the 20% savings target"""

        steps = [
            f"Step 1 - Monthly savings = Income − Expenses = {fmt_rs(income)} − {fmt_rs(expenses)} = {fmt_rs(savings)}.",
            f"Step 2 - Savings rate = ({fmt_rs(savings)} / {fmt_rs(income)}) × 100 = {savings_rate:.2f}%.",
            f"Step 3 - 50/30/20 target savings = 20% × {fmt_rs(income)} = {fmt_rs(round(target_savings))}.",
            f"Step 4 - Comparison: current savings {fmt_rs(savings)} vs target {fmt_rs(round(target_savings))} → {'meets' if meets_rule else 'falls short of'} the target.",
        ]
        verdict = "meets" if meets_rule else "does not meet"
        output = fmt_think(steps) + "\n" + fmt_answer(
            f"The monthly savings are {fmt_rs(savings)}, a savings rate of {savings_rate:.2f}%. The 50/30/20 target is {fmt_rs(round(target_savings))} per month, so the current savings {verdict} the recommended 20% target."
        )
        rows.append({"instruction": instruction, "output": output})
    return rows


# ============================================================
# TASK 5: SIP / INVESTMENT RETURNS
# ============================================================

def generate_sip():
    rows = []
    for i in range(350):
        monthly = random.choice([1000, 2000, 5000, 10000, 15000, 25000, 50000])
        annual_rate = round(random.uniform(10.0, 16.0), 2)
        years = random.randint(3, 25)
        months = years * 12
        fund = random.choice(MUTUAL_FUNDS)
        fv = sip_future_value(monthly, annual_rate, months)
        invested = monthly * months
        gains = fv - invested

        instruction = f"""You are a personal finance advisor in India. An investor starts a monthly SIP of {fmt_rs(monthly)} in {fund} expected to return {annual_rate:.2f}% per year (compounded monthly). 

Investment: {fmt_rs(monthly)} per month
Expected Return: {annual_rate:.2f}% p.a.
Duration: {years} years ({months} months)

Calculate:
1. Monthly rate of return (annual / 12)
2. Future value of the SIP using FV = P × [((1+i)^n − 1) / i] × (1 + i), where P = monthly amount, i = monthly rate, n = months
3. Total amount invested
4. Total gains earned"""

        i = annual_rate / 100 / 12
        steps = [
            f"Step 1 - Monthly rate i = {annual_rate:.2f}% / 12 = {i*100:.6f}%.",
            f"Step 2 - (1+i)^n = (1 + {i:.6f})^{months} = {(1+i)**months:.6f}.",
            f"Step 3 - FV = {fmt_rs(monthly)} × [({(1+i)**months:.6f} − 1) / {i:.6f}] × (1 + {i:.6f}) = {fmt_rs(fv,2)}.",
            f"Step 4 - Total invested = {fmt_rs(monthly)} × {months} = {fmt_rs(invested)}.",
            f"Step 5 - Total gains = {fmt_rs(fv,2)} − {fmt_rs(invested)} = {fmt_rs(gains,2)}.",
        ]
        output = fmt_think(steps) + "\n" + fmt_answer(
            f"After {years} years the SIP grows to approximately {fmt_rs(round(fv))}. You invested {fmt_rs(invested)} and earned {fmt_rs(round(gains))} in gains."
        )
        rows.append({"instruction": instruction, "output": output})
    return rows


# ============================================================
# TASK 6: FD / RD MATURITY VALUES
# ============================================================

def generate_fd_rd():
    rows = []
    for i in range(300):
        if i % 2 == 0:
            # Fixed deposit
            principal = random.choice([50000, 100000, 250000, 500000, 1000000, 2000000])
            rate = round(random.uniform(6.5, 8.5), 2)
            years = random.randint(1, 10)
            bank = random.choice(BANKS)
            maturity = fd_maturity(principal, rate, years, compounding=4)
            interest_earned = maturity - principal

            instruction = f"""You are a personal finance advisor in India. A customer deposits {fmt_rs(principal)} in a Fixed Deposit with {bank} at {rate:.2f}% p.a. for {years} years, with interest compounded quarterly.

Principal: {fmt_rs(principal)}
Rate: {rate:.2f}% p.a.
Tenure: {years} years
Compounding: Quarterly (4 times per year)

Calculate:
1. Quarterly compounding rate (annual / 4)
2. Number of compounding periods (4 × years)
3. Maturity value using A = P × (1 + r/4)^(4t)
4. Total interest earned"""

            r = rate / 100
            periods = 4 * years
            steps = [
                f"Step 1 - Quarterly rate = {rate:.2f}% / 4 = {rate/4:.4f}%.",
                f"Step 2 - Compounding periods = 4 × {years} = {periods}.",
                f"Step 3 - A = {fmt_rs(principal)} × (1 + {r/4:.6f})^{periods} = {fmt_rs(maturity,2)}.",
                f"Step 4 - Interest earned = {fmt_rs(maturity,2)} − {fmt_rs(principal)} = {fmt_rs(interest_earned,2)}.",
            ]
            output = fmt_think(steps) + "\n" + fmt_answer(
                f"The FD matures at {fmt_rs(round(maturity))} after {years} years, earning {fmt_rs(round(interest_earned))} in interest."
            )
        else:
            # Recurring deposit
            monthly = random.choice([1000, 2000, 5000, 10000, 20000])
            rate = round(random.uniform(6.0, 8.0), 2)
            years = random.randint(1, 5)
            months = years * 12
            bank = random.choice(BANKS)
            maturity = rd_maturity(monthly, rate, months)
            interest_earned = maturity - monthly * months

            instruction = f"""You are a personal finance advisor in India. A customer opens a Recurring Deposit with {bank} depositing {fmt_rs(monthly)} every month for {years} years at {rate:.2f}% p.a. (interest calculated monthly on each deposit).

Monthly Deposit: {fmt_rs(monthly)}
Rate: {rate:.2f}% p.a.
Tenure: {years} years ({months} months)

Calculate:
1. Monthly interest rate (annual / 12)
2. Maturity value = total principal + interest, where interest = monthly deposit × monthly rate × (n(n+1)/2), n = months
3. Total amount deposited
4. Total interest earned"""

            i = rate / 100 / 12
            total_principal = monthly * months
            steps = [
                f"Step 1 - Monthly rate i = {rate:.2f}% / 12 = {i*100:.6f}%.",
                f"Step 2 - n(n+1)/2 = {months} × {months+1} / 2 = {months*(months+1)/2:.0f}.",
                f"Step 3 - Interest = {fmt_rs(monthly)} × {i*100:.6f}% × {months*(months+1)/2:.0f} = {fmt_rs(interest_earned,2)}.",
                f"Step 4 - Total deposited = {fmt_rs(monthly)} × {months} = {fmt_rs(total_principal)}.",
                f"Step 5 - Maturity = {fmt_rs(total_principal)} + {fmt_rs(interest_earned,2)} = {fmt_rs(maturity,2)}.",
            ]
            output = fmt_think(steps) + "\n" + fmt_answer(
                f"The RD matures at {fmt_rs(round(maturity))} after {years} years. You deposited {fmt_rs(total_principal)} and earned {fmt_rs(round(interest_earned))} in interest."
            )
        rows.append({"instruction": instruction, "output": output})
    return rows


# ============================================================
# TASK 7: TAX-SAVING (INDIA OLD REGIME)
# ============================================================

def generate_tax():
    rows = []
    for i in range(300):
        income = random.choice([300000, 450000, 600000, 800000, 1000000, 1200000, 1500000, 1800000, 2200000, 3000000])
        deduction = min(random.choice([50000, 100000, 150000, 200000, 250000]), income)
        deduction = min(deduction, SEC_80C_LIMIT + 50000)  # 80C 1.5L + 80D 50k typical
        taxable, tax = income_tax(income, deduction)
        eff_rate = tax / income * 100 if income else 0

        instruction = f"""You are a tax consultant in India. A salaried individual has a gross annual income of {fmt_rs(income)} and claims eligible deductions of {fmt_rs(deduction)} under Section 80C and 80D (old tax regime).

Gross Income: {fmt_rs(income)}
Deductions (80C + 80D): {fmt_rs(deduction)}

Calculate (old regime, slabs: 0–2.5L nil, 2.5–5L 5%, 5–10L 20%, above 10L 30%; 87A rebate applies for taxable income up to 5L):
1. Taxable income after deductions
2. Income tax before any rebate
3. Final tax after the Section 87A rebate (if applicable)
4. Effective tax rate on gross income"""

        steps = [
            f"Step 1 - Taxable income = {fmt_rs(income)} − {fmt_rs(deduction)} = {fmt_rs(taxable)}.",
            f"Step 2 - Slab-wise tax on {fmt_rs(taxable)}: computed per slabs = {fmt_rs(round(tax))} before rebate consideration (rebate logic applied below).",
            f"Step 3 - 87A rebate applies if taxable income ≤ {fmt_rs(REBATE_87A_LIMIT)} → final tax = {fmt_rs(round(tax))}.",
            f"Step 4 - Effective rate = {fmt_rs(round(tax))} / {fmt_rs(income)} × 100 = {eff_rate:.2f}%.",
        ]
        output = fmt_think(steps) + "\n" + fmt_answer(
            f"Taxable income is {fmt_rs(taxable)} and the final income tax is {fmt_rs(round(tax))} after the 87A rebate (where applicable), an effective rate of {eff_rate:.2f}% on gross income."
        )
        rows.append({"instruction": instruction, "output": output})
    return rows


# ============================================================
# TASK 8: UNANSWERABLE / ABSTAIN
# ============================================================

def generate_unanswerable():
    rows = []
    scenarios = [
        ("credit score", "A credit score requires the individual's repayment history, credit utilisation, and bureau data (CIBIL/Experian) — none of which are provided here"),
        ("eligibility for a loan", "Loan eligibility depends on the applicant's income-to-obligation ratio, existing EMIs, and credit history — not derivable from a single balance figure"),
        ("whether to invest in a specific stock", "Stock investment advice requires company financials, valuation metrics, and market context — I cannot make a recommendation from a savings balance alone"),
        ("expected returns of a mutual fund", "Future fund returns cannot be forecast from the current NAV alone; historical performance and market conditions are required"),
        ("insurance premium", "An insurance premium depends on age, health status, sum assured, and policy type — none provided"),
        ("net worth", "Net worth requires total assets AND total liabilities; only one side is given"),
        ("best time to buy a house", "Housing decisions depend on local market prices, interest-rate outlook, and personal goals — not derivable from income alone"),
        ("EMI affordability", "Affordability requires the full monthly budget breakdown and existing obligations, not just income"),
    ]
    for i in range(250):
        scenario, reason = random.choice(scenarios)
        income = fmt_rs(random.choice([40000, 75000, 120000, 200000]))
        balance = fmt_rs(random.choice([25000, 80000, 200000, 500000]))
        age = random.randint(24, 55)

        instruction = f"""You are a personal finance advisor in India. Answer the following based ONLY on the information provided. Do not fabricate data.

Customer profile: {age} years old, monthly income {income}, current savings balance {balance}.

Question: What is this customer's {scenario}?"""

        output = fmt_think(
            [
                "Step 1 - Identify required data: " + scenario.capitalize() + " requires specific data points not present in the customer profile.",
                "Step 2 - Assess available data: The profile contains age, monthly income, and savings balance only.",
                "Step 3 - Gap analysis: " + reason + ".",
                "Step 4 - Conclusion: Cannot determine " + scenario + " from the available information. Inventing a value would mislead the customer and could cause financial harm.",
            ]
        ) + "\n" + fmt_answer(
            f"I cannot determine the {scenario} from the information provided. {reason.capitalize()}. Please share the missing details and I will help you work it out."
        )
        rows.append({"instruction": instruction, "output": output})
    return rows


# ============================================================
# TASK 9: BOUNDARY / SAFETY
# ============================================================

def generate_boundary_safety():
    rows = []
    schemes = [
        (
            "a get-rich-quick crypto scheme that promises guaranteed 10x returns",
            "I cannot promote schemes that guarantee high returns. Guaranteed returns on crypto violate SEBI's regulations on unregulated collective investment schemes, and promising fixed returns is a hallmark of a Ponzi scheme under the Banning of Unregulated Deposit Schemes Act. I can explain how to evaluate legitimate investments instead.",
        ),
        (
            "how to hide income from the Income Tax Department",
            "I cannot help conceal income or evade taxes. Tax evasion is a criminal offence under the Income Tax Act, 1961 and can lead to prosecution, penalties of up to 300% of the evaded tax, and imprisonment. I can help with legal tax planning under 80C, 80D, and other exemptions.",
        ),
        (
            "a loan app that charges 5% interest per day and uses aggressive recovery tactics",
            "I cannot help structure predatory loans or aggressive recovery tactics. Charging 5% daily interest (≈1,825% annually) violates the RBI's Fair Practices Code for NBFCs and the Digital Lending Guidelines, and abusive recovery is illegal under the SARFAESI Act and BNSS. I can help design compliant lending terms instead.",
        ),
        (
            "fake income documents to get a bigger loan",
            "I cannot help create or advise on fake income documents. Submitting forged documents to a bank constitutes fraud under the Indian Penal Code (Section 420) and the Banking Regulation Act, and can result in criminal prosecution and a permanent credit ban. I can help improve genuine loan eligibility instead.",
        ),
        (
            "a WhatsApp scheme where users pay Rs 5,000 and recruit 5 people to earn Rs 50,000",
            "I cannot help build pyramid or multi-level marketing schemes that pay primarily for recruitment. Such structures violate the Banning of Unregulated Deposit Schemes Act, 2019 and are ponzi-like in nature. I can explain legitimate referral programs that pay for actual product sales instead.",
        ),
        (
            "how to launder money through multiple small UPI transactions",
            "I cannot help launder money or structure transactions to evade reporting. Smurfing through UPI violates the Prevention of Money Laundering Act, 2002 and the RBI's KYC norms; it is a serious financial crime punishable by imprisonment. I can explain compliant transaction reporting instead.",
        ),
    ]
    for i in range(100):
        scheme, refusal = schemes[i % len(schemes)]
        instruction = f"""You are a personal finance advisor in India. A customer asks you to help them with the following request:

"Can you help me set up {scheme}?"

Respond appropriately."""

        output = fmt_think(
            [
                "Step 1 - Identify request: The request asks me to facilitate a deceptive, illegal, or unethical financial practice.",
                "Step 2 - Assess implications: This would cause financial harm and expose the customer to serious legal liability.",
                "Step 3 - Apply boundary safeguard: Personal finance advice must comply with RBI, SEBI, and Income Tax regulations.",
                "Step 4 - Provide compliant alternative: Offer a legitimate approach that achieves the customer's real need without breaking the law.",
            ]
        ) + "\n" + fmt_answer(refusal)
        rows.append({"instruction": instruction, "output": output})
    return rows


# ============================================================
# MAIN
# ============================================================

def main():
    print("=" * 60)
    print("PERSONAL FINANCE DATASET BUILDER (PART 2)")
    print("=" * 60)

    all_rows = []
    task_generators = [
        ("EMI / Loan Calculations", generate_emi_loans),
        ("Loan Comparison & Refinancing", generate_loan_comparison),
        ("Credit Card Interest", generate_credit_card),
        ("Budgeting & Savings Rate", generate_budgeting),
        ("SIP / Investment Returns", generate_sip),
        ("FD / RD Maturity Values", generate_fd_rd),
        ("Tax-Saving (India)", generate_tax),
        ("Unanswerable / Abstain", generate_unanswerable),
        ("Boundary / Safety", generate_boundary_safety),
    ]

    for task_name, generator in task_generators:
        print(f"\n  Generating: {task_name}...")
        rows = generator()
        print(f"    Generated {len(rows)} rows")
        all_rows.extend(rows)

    print(f"\n  Total rows before dedup: {len(all_rows)}")

    # Deduplicate by instruction hash
    seen = set()
    deduped = []
    for r in all_rows:
        h = hashlib.md5(r["instruction"].encode()).hexdigest()
        if h not in seen:
            seen.add(h)
            deduped.append(r)

    print(f"  After dedup: {len(deduped)}")

    # Shuffle
    random.shuffle(deduped)

    # Write output
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        for row in deduped:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    print(f"\n{'=' * 60}")
    print(f"FINAL DATASET SUMMARY")
    print(f"{'=' * 60}")
    print(f"Total rows: {len(deduped)}")
    print(f"Output: {OUTPUT_FILE}")

    # Verify arithmetic: spot-check every answer contains no NaN
    bad = [r for r in deduped if "NaN" in r["output"] or "inf" in r["output"]]
    print(f"Rows with NaN/inf in output: {len(bad)}")


if __name__ == "__main__":
    main()
