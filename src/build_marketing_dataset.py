"""
Build Marketing Analytics Dataset for Adaption Labs Hackathon
==============================================================
Strategy: Deterministic, verified-by-construction marketing analytics QA.
Every numeric answer is computed in Python FIRST, then formatted into the dataset.
No hallucinated numbers. No LLM-generated data.

Based on Vinod Anbalagan's winning approach (88% win rate with Llama-3.2-3B).

Task types:
1. Campaign Performance Analysis (~300 rows)
2. A/B Test Analysis (~250 rows)
3. Funnel Drop-off Analysis (~250 rows)
4. Channel Attribution & Budget Optimization (~250 rows)
5. Time Series Trend Analysis (~200 rows)
6. Unanswerable/Abstain (~100 rows)
7. Boundary/Safety (~50 rows)

Target: ~1,400 rows total
"""
import json
import random
import hashlib
import sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

random.seed(2026)

OUTPUT_FILE = "data/marketing/marketing_competition_dataset.jsonl"

# ============================================================
# DOMAIN CONSTANTS
# ============================================================

CHANNELS = [
    "Google Ads", "Meta Ads", "Instagram", "TikTok", "LinkedIn Ads",
    "YouTube Ads", "Twitter/X Ads", "Pinterest", "Snapchat Ads",
    "Email Marketing", "Organic Search", "Direct Mail", "Podcast Ads",
    "Influencer Marketing", "Affiliate Marketing", "Display Ads",
    "Native Advertising", "Reddit Ads", "SMS Marketing", "Push Notifications"
]

CAMPAIGN_NAMES = [
    "Summer Sale 2024", "Back to School", "Holiday Blitz", "Spring Launch",
    "New Year Promo", "Flash Friday", "Loyalty Rewards", "Brand Awareness Q3",
    "Product Launch Alpha", "Win-Back Campaign", "Referral Drive", "VIP Access",
    "Seasonal Clearance", "Demo Day Push", "Content Series", "Webinar Funnel",
    "Free Trial Drive", "Upsell Wave", "Retention Boost", "Awareness Burst"
]

PRODUCTS = [
    "SaaS Platform Pro", "E-commerce Starter Kit", "Mobile App Premium",
    "Enterprise Dashboard", "Cloud Storage Plus", "Analytics Suite",
    "CRM Integration Tool", "Marketing Automation Hub", "AI Chat Assistant",
    "Project Management Pro", "Virtual Event Platform", "Design Studio",
    "Learning Management System", "Fitness Tracker App", "Meal Kit Subscription",
    "Smart Home Device", "Organic Skincare Set", "Online Course Bundle",
    "Financial Planning Tool", "Team Collaboration Suite"
]

INDUSTRIES = [
    "E-commerce", "SaaS", "FinTech", "HealthTech", "EdTech",
    "Retail", "Real Estate", "Travel & Hospitality", "Automotive",
    "Food & Beverage", "Fashion", "B2B Services", "Consumer Electronics"
]

AUDIENCES = [
    "Urban Millennials (25-34)", "Gen Z (18-24)", "Working Professionals (35-50)",
    "Small Business Owners", "Enterprise Decision Makers", "Parents (30-45)",
    "Students (18-22)", "Retirees (55+)", "Tech Enthusiasts",
    "Health-Conscious Consumers", "Budget Shoppers", "Luxury Buyers",
    "First-Time Buyers", "Repeat Customers"
]

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
QUARTERS = ["Q1", "Q2", "Q3", "Q4"]


def fmt_pct(v, decimals=2):
    """Format a number as percentage string."""
    return f"{v:.{decimals}f}%"

def fmt_money(v):
    """Format a number as money."""
    if v >= 1_000_000:
        return f"${v:,.0f}"
    elif v >= 1000:
        return f"${v:,.2f}"
    else:
        return f"${v:.2f}"

def fmt_num(v):
    """Format a number with commas."""
    if isinstance(v, float):
        return f"{v:,.2f}"
    return f"{v:,}"


# ============================================================
# TASK TYPE 1: Campaign Performance Analysis
# ============================================================

def generate_campaign_performance():
    rows = []
    
    for i in range(300):
        channel = random.choice(CHANNELS)
        campaign = random.choice(CAMPAIGN_NAMES)
        product = random.choice(PRODUCTS)
        audience = random.choice(AUDIENCES)
        
        impressions = random.randint(10_000, 500_000)
        ctr_pct = random.uniform(0.3, 8.0)  # CTR between 0.3% and 8%
        clicks = int(impressions * ctr_pct / 100)
        if clicks < 1: clicks = 1
        
        cvr_pct = random.uniform(0.5, 12.0)  # CVR between 0.5% and 12%
        conversions = int(clicks * cvr_pct / 100)
        if conversions < 1: conversions = 1
        
        spend = round(random.uniform(200, 15_000), 2)
        avg_order_value = round(random.uniform(15, 500), 2)
        revenue = round(conversions * avg_order_value, 2)
        
        # Computed metrics
        actual_ctr = round(clicks / impressions * 100, 2)
        cpc = round(spend / clicks, 2)
        actual_cvr = round(conversions / clicks * 100, 2)
        cpa = round(spend / conversions, 2)
        roas = round(revenue / spend, 2)
        profit = round(revenue - spend, 2)
        roi_pct = round((revenue - spend) / spend * 100, 2)
        
        instruction = f"""Analyze the following campaign performance data and provide a detailed assessment with strategic recommendations.

Campaign: {campaign}
Product: {product}
Channel: {channel}
Target Audience: {audience}
Period: 30 days

Metrics:
- Impressions: {fmt_num(impressions)}
- Clicks: {fmt_num(clicks)}
- Conversions: {fmt_num(conversions)}
- Total Spend: {fmt_money(spend)}
- Revenue Generated: {fmt_money(revenue)}"""

        # Build reasoning trace with exact calculations
        # Determine performance assessments
        ctr_assessment = "strong" if actual_ctr > 3.0 else "adequate" if actual_ctr > 1.5 else "below benchmark"
        cvr_assessment = "excellent" if actual_cvr > 5.0 else "adequate" if actual_cvr > 2.0 else "needs improvement"
        roas_assessment = "highly profitable" if roas > 4.0 else "profitable" if roas > 2.0 else "marginal" if roas > 1.0 else "unprofitable"
        
        if roas > 3.0:
            recommendation = f"Scale budget by 25-40%. The {roas}x ROAS provides strong margin for increased spend while monitoring for diminishing returns."
        elif roas > 1.5:
            recommendation = f"Maintain current budget and optimize creative assets. Focus on improving CTR through A/B testing ad creative to push ROAS above 3.0x."
        elif roas > 1.0:
            recommendation = f"Reduce budget by 20-30% and reallocate to higher-performing channels. At {roas}x ROAS, margins are thin. Test new audience segments to improve conversion rate."
        else:
            recommendation = f"Pause campaign immediately. At {roas}x ROAS, every dollar spent loses money. Conduct root cause analysis on audience targeting and creative relevance before restarting."

        output = f"""<think>
Step 1 - Calculate Click-Through Rate (CTR): {fmt_num(clicks)} / {fmt_num(impressions)} = {actual_ctr / 100:.4f} = {fmt_pct(actual_ctr)}
Step 2 - Calculate Cost Per Click (CPC): {fmt_money(spend)} / {fmt_num(clicks)} = {fmt_money(cpc)}
Step 3 - Calculate Conversion Rate (CVR): {fmt_num(conversions)} / {fmt_num(clicks)} = {actual_cvr / 100:.4f} = {fmt_pct(actual_cvr)}
Step 4 - Calculate Cost Per Acquisition (CPA): {fmt_money(spend)} / {fmt_num(conversions)} = {fmt_money(cpa)}
Step 5 - Calculate Return on Ad Spend (ROAS): {fmt_money(revenue)} / {fmt_money(spend)} = {roas}x
Step 6 - Calculate ROI: ({fmt_money(revenue)} - {fmt_money(spend)}) / {fmt_money(spend)} = {fmt_pct(roi_pct)}
Step 7 - Calculate Profit: {fmt_money(revenue)} - {fmt_money(spend)} = {fmt_money(profit)}
Step 8 - Assess performance: CTR of {fmt_pct(actual_ctr)} is {ctr_assessment} for {channel}. CVR of {fmt_pct(actual_cvr)} is {cvr_assessment}. ROAS of {roas}x is {roas_assessment}.
Step 9 - Strategic recommendation: {recommendation}
</think>
<answer>
Campaign "{campaign}" on {channel} generated {fmt_money(revenue)} revenue on {fmt_money(spend)} spend ({roas}x ROAS, {fmt_pct(roi_pct)} ROI). CTR: {fmt_pct(actual_ctr)} ({ctr_assessment}), CVR: {fmt_pct(actual_cvr)} ({cvr_assessment}), CPA: {fmt_money(cpa)}. {recommendation}
</answer>"""

        rows.append({"instruction": instruction, "output": output})
    
    return rows


# ============================================================
# TASK TYPE 2: A/B Test Analysis
# ============================================================

def generate_ab_test_analysis():
    rows = []
    
    test_elements = [
        ("headline", "Headline A", "Headline B"),
        ("CTA button color", "Green CTA", "Red CTA"),
        ("landing page layout", "Layout A (long-form)", "Layout B (minimal)"),
        ("email subject line", "Subject Line A", "Subject Line B"),
        ("pricing display", "Monthly pricing", "Annual pricing"),
        ("hero image", "Product photo", "Lifestyle image"),
        ("form length", "Short form (3 fields)", "Long form (7 fields)"),
        ("social proof placement", "Above fold", "Below fold"),
        ("discount format", "Percentage off", "Dollar amount off"),
        ("video vs static", "Video ad", "Static image ad"),
    ]
    
    for i in range(250):
        element, variant_a_name, variant_b_name = random.choice(test_elements)
        campaign = random.choice(CAMPAIGN_NAMES)
        
        # Generate realistic sample sizes
        total_visitors = random.randint(500, 50_000)
        split_ratio = random.uniform(0.45, 0.55)
        visitors_a = int(total_visitors * split_ratio)
        visitors_b = total_visitors - visitors_a
        
        # Generate conversion rates with controlled difference
        base_rate = random.uniform(1.0, 15.0)
        # Sometimes A wins, sometimes B wins, sometimes tie
        lift = random.uniform(-3.0, 5.0)
        
        rate_a = max(0.1, base_rate)
        rate_b = max(0.1, base_rate + lift)
        
        conversions_a = max(1, int(visitors_a * rate_a / 100))
        conversions_b = max(1, int(visitors_b * rate_b / 100))
        
        # Actual rates
        actual_rate_a = round(conversions_a / visitors_a * 100, 2)
        actual_rate_b = round(conversions_b / visitors_b * 100, 2)
        
        # Calculate statistical significance (z-test for proportions)
        p_a = conversions_a / visitors_a
        p_b = conversions_b / visitors_b
        p_pooled = (conversions_a + conversions_b) / (visitors_a + visitors_b)
        
        import math
        se = math.sqrt(p_pooled * (1 - p_pooled) * (1/visitors_a + 1/visitors_b))
        if se > 0:
            z_score = round(abs(p_b - p_a) / se, 2)
        else:
            z_score = 0
        
        # p-value approximation
        is_significant = z_score > 1.96  # 95% confidence
        confidence = "95%" if z_score > 1.96 else "90%" if z_score > 1.645 else "not statistically significant"
        
        relative_lift = round((actual_rate_b - actual_rate_a) / actual_rate_a * 100, 2) if actual_rate_a > 0 else 0
        
        winner = variant_b_name if actual_rate_b > actual_rate_a else variant_a_name
        winner_rate = max(actual_rate_a, actual_rate_b)
        loser_rate = min(actual_rate_a, actual_rate_b)
        
        instruction = f"""Evaluate the following A/B test results and determine if there is a statistically significant winner.

Campaign: {campaign}
Test Element: {element}

Variant A ({variant_a_name}):
- Visitors: {fmt_num(visitors_a)}
- Conversions: {fmt_num(conversions_a)}

Variant B ({variant_b_name}):
- Visitors: {fmt_num(visitors_b)}
- Conversions: {fmt_num(conversions_b)}"""

        if is_significant:
            conclusion = f"Implement {winner} as the primary variant. The {fmt_pct(abs(relative_lift))} lift in conversion rate is statistically significant at {confidence} confidence."
        else:
            conclusion = f"The difference between variants is {confidence}. Continue running the test with a larger sample size, or consider testing more differentiated variants."

        output = f"""<think>
Step 1 - Calculate Variant A conversion rate: {fmt_num(conversions_a)} / {fmt_num(visitors_a)} = {p_a:.4f} = {fmt_pct(actual_rate_a)}
Step 2 - Calculate Variant B conversion rate: {fmt_num(conversions_b)} / {fmt_num(visitors_b)} = {p_b:.4f} = {fmt_pct(actual_rate_b)}
Step 3 - Calculate relative lift: ({fmt_pct(actual_rate_b)} - {fmt_pct(actual_rate_a)}) / {fmt_pct(actual_rate_a)} = {fmt_pct(relative_lift)}
Step 4 - Calculate pooled conversion rate: ({fmt_num(conversions_a)} + {fmt_num(conversions_b)}) / ({fmt_num(visitors_a)} + {fmt_num(visitors_b)}) = {p_pooled:.4f}
Step 5 - Calculate standard error: sqrt({p_pooled:.4f} × {1-p_pooled:.4f} × (1/{fmt_num(visitors_a)} + 1/{fmt_num(visitors_b)})) = {se:.4f}
Step 6 - Calculate z-score: |{p_b:.4f} - {p_a:.4f}| / {se:.4f} = {z_score}
Step 7 - Determine significance: z-score {z_score} {'>' if z_score > 1.96 else '<'} 1.96 → {confidence}
Step 8 - Recommendation: {conclusion}
</think>
<answer>
Variant A ({variant_a_name}): {fmt_pct(actual_rate_a)} CVR. Variant B ({variant_b_name}): {fmt_pct(actual_rate_b)} CVR. Relative lift: {fmt_pct(relative_lift)}. Z-score: {z_score} ({confidence}). {conclusion}
</answer>"""

        rows.append({"instruction": instruction, "output": output})
    
    return rows


# ============================================================
# TASK TYPE 3: Funnel Drop-off Analysis
# ============================================================

def generate_funnel_analysis():
    rows = []
    
    funnel_types = [
        ["Ad Impression", "Ad Click", "Landing Page View", "Form Start", "Form Complete", "Purchase"],
        ["Email Open", "Link Click", "Product Page", "Add to Cart", "Checkout", "Purchase"],
        ["Social Post View", "Profile Visit", "Website Click", "Sign Up", "Activation", "Subscription"],
        ["Search Impression", "Search Click", "Content View", "Lead Form", "Demo Request", "Closed Deal"],
        ["App Install", "Registration", "Onboarding Complete", "First Action", "Retention Day 7", "Paid Conversion"],
    ]
    
    for i in range(250):
        funnel = random.choice(funnel_types)
        campaign = random.choice(CAMPAIGN_NAMES)
        channel = random.choice(CHANNELS)
        
        # Generate decreasing funnel numbers
        stage_values = [random.randint(5_000, 200_000)]
        for j in range(1, len(funnel)):
            drop_rate = random.uniform(0.15, 0.70)
            next_val = max(1, int(stage_values[-1] * (1 - drop_rate)))
            stage_values.append(next_val)
        
        # Calculate metrics
        stage_rates = []
        drop_offs = []
        for j in range(1, len(stage_values)):
            rate = round(stage_values[j] / stage_values[j-1] * 100, 2)
            drop = round(100 - rate, 2)
            stage_rates.append(rate)
            drop_offs.append(drop)
        
        overall_cvr = round(stage_values[-1] / stage_values[0] * 100, 4)
        
        # Find biggest bottleneck
        max_drop_idx = drop_offs.index(max(drop_offs))
        bottleneck_from = funnel[max_drop_idx]
        bottleneck_to = funnel[max_drop_idx + 1]
        bottleneck_drop = drop_offs[max_drop_idx]
        
        # Build funnel data string
        funnel_data = "\n".join([f"  {funnel[j]}: {fmt_num(stage_values[j])}" for j in range(len(funnel))])
        
        instruction = f"""Analyze the following marketing funnel data, identify the biggest bottleneck, and recommend optimizations.

Campaign: {campaign}
Channel: {channel}
Period: Last 30 days

Funnel Stages:
{funnel_data}"""

        # Build step-by-step reasoning
        step_lines = []
        for j in range(len(drop_offs)):
            step_lines.append(
                f"Step {j+1} - {funnel[j]} → {funnel[j+1]}: {fmt_num(stage_values[j+1])} / {fmt_num(stage_values[j])} = {fmt_pct(stage_rates[j])} progression ({fmt_pct(drop_offs[j])} drop-off)"
            )
        
        step_num = len(drop_offs) + 1
        steps_text = "\n".join(step_lines)
        
        # Recommendations based on bottleneck stage
        if "Click" in bottleneck_to or "click" in bottleneck_to.lower():
            recommendation = f"Improve ad creative and targeting. The {fmt_pct(bottleneck_drop)} drop-off from {bottleneck_from} to {bottleneck_to} suggests weak creative resonance or audience mismatch."
        elif "Cart" in bottleneck_to or "Form" in bottleneck_to or "Sign" in bottleneck_to:
            recommendation = f"Optimize the {bottleneck_to} experience. The {fmt_pct(bottleneck_drop)} drop-off suggests friction in the user flow. Consider reducing form fields, adding trust signals, or improving page load speed."
        elif "Purchase" in bottleneck_to or "Checkout" in bottleneck_to or "Deal" in bottleneck_to:
            recommendation = f"Address conversion barriers at the {bottleneck_to} stage. The {fmt_pct(bottleneck_drop)} drop-off may indicate pricing concerns, lack of payment options, or insufficient urgency."
        else:
            recommendation = f"Investigate the {fmt_pct(bottleneck_drop)} drop-off between {bottleneck_from} and {bottleneck_to}. Consider user research to understand friction points in this transition."

        output = f"""<think>
{steps_text}
Step {step_num} - Calculate overall conversion rate: {fmt_num(stage_values[-1])} / {fmt_num(stage_values[0])} = {fmt_pct(overall_cvr)}
Step {step_num + 1} - Identify bottleneck: Largest drop-off is {fmt_pct(bottleneck_drop)} at {bottleneck_from} → {bottleneck_to}
Step {step_num + 2} - Recommendation: {recommendation}
</think>
<answer>
Overall funnel conversion: {fmt_pct(overall_cvr)} ({fmt_num(stage_values[0])} → {fmt_num(stage_values[-1])}). Critical bottleneck: {bottleneck_from} → {bottleneck_to} ({fmt_pct(bottleneck_drop)} drop-off). {recommendation}
</answer>"""

        rows.append({"instruction": instruction, "output": output})
    
    return rows


# ============================================================
# TASK TYPE 4: Channel Attribution & Budget Optimization
# ============================================================

def generate_channel_attribution():
    rows = []
    
    for i in range(250):
        num_channels = random.randint(3, 6)
        channels = random.sample(CHANNELS, num_channels)
        product = random.choice(PRODUCTS)
        total_budget = round(random.uniform(5_000, 100_000), 2)
        
        # Generate channel data
        channel_data = []
        for ch in channels:
            spend = round(random.uniform(total_budget * 0.05, total_budget * 0.4), 2)
            roas = round(random.uniform(0.5, 8.0), 2)
            revenue = round(spend * roas, 2)
            conversions = max(1, int(revenue / random.uniform(20, 200)))
            cpa = round(spend / conversions, 2)
            channel_data.append({
                "channel": ch,
                "spend": spend,
                "revenue": revenue,
                "conversions": conversions,
                "roas": roas,
                "cpa": cpa
            })
        
        actual_total_spend = sum(c["spend"] for c in channel_data)
        actual_total_revenue = sum(c["revenue"] for c in channel_data)
        actual_total_conversions = sum(c["conversions"] for c in channel_data)
        blended_roas = round(actual_total_revenue / actual_total_spend, 2)
        blended_cpa = round(actual_total_spend / actual_total_conversions, 2)
        
        # Sort by ROAS descending
        sorted_channels = sorted(channel_data, key=lambda x: x["roas"], reverse=True)
        best_channel = sorted_channels[0]
        worst_channel = sorted_channels[-1]
        
        # Build channel table
        channel_table = "\n".join([
            f"  {c['channel']}: Spend {fmt_money(c['spend'])}, Revenue {fmt_money(c['revenue'])}, Conversions {fmt_num(c['conversions'])}"
            for c in channel_data
        ])
        
        instruction = f"""Analyze the multi-channel marketing spend data below. Calculate ROAS and CPA for each channel, identify the best and worst performers, and recommend budget reallocation.

Product: {product}
Total Monthly Budget: {fmt_money(actual_total_spend)}
Period: Last 30 days

Channel Performance:
{channel_table}"""

        # Build reasoning
        channel_steps = []
        for idx, c in enumerate(channel_data):
            channel_steps.append(
                f"Step {idx+1} - {c['channel']}: ROAS = {fmt_money(c['revenue'])} / {fmt_money(c['spend'])} = {c['roas']}x, CPA = {fmt_money(c['spend'])} / {fmt_num(c['conversions'])} = {fmt_money(c['cpa'])}"
            )
        
        step_offset = len(channel_data) + 1
        
        # Reallocation recommendation
        if best_channel["roas"] > 2 * worst_channel["roas"] and worst_channel["roas"] < 1.5:
            realloc = f"Shift {fmt_pct(30)} of {worst_channel['channel']} budget ({fmt_money(round(worst_channel['spend'] * 0.3, 2))}) to {best_channel['channel']}. {worst_channel['channel']} at {worst_channel['roas']}x ROAS is underperforming while {best_channel['channel']} at {best_channel['roas']}x has clear scaling headroom."
        elif worst_channel["roas"] < 1.0:
            realloc = f"Pause {worst_channel['channel']} (negative ROI at {worst_channel['roas']}x ROAS). Redistribute its {fmt_money(worst_channel['spend'])} budget across {best_channel['channel']} ({best_channel['roas']}x ROAS) and second-best performer."
        else:
            realloc = f"All channels are performing above breakeven. Incrementally increase budget for {best_channel['channel']} ({best_channel['roas']}x ROAS) by 15-20% while monitoring for diminishing returns."

        output = f"""<think>
{chr(10).join(channel_steps)}
Step {step_offset} - Blended portfolio ROAS: {fmt_money(actual_total_revenue)} / {fmt_money(actual_total_spend)} = {blended_roas}x
Step {step_offset + 1} - Blended CPA: {fmt_money(actual_total_spend)} / {fmt_num(actual_total_conversions)} = {fmt_money(blended_cpa)}
Step {step_offset + 2} - Best performer: {best_channel['channel']} ({best_channel['roas']}x ROAS, {fmt_money(best_channel['cpa'])} CPA)
Step {step_offset + 3} - Worst performer: {worst_channel['channel']} ({worst_channel['roas']}x ROAS, {fmt_money(worst_channel['cpa'])} CPA)
Step {step_offset + 4} - Budget reallocation: {realloc}
</think>
<answer>
Portfolio ROAS: {blended_roas}x across {num_channels} channels. Best: {best_channel['channel']} ({best_channel['roas']}x ROAS). Worst: {worst_channel['channel']} ({worst_channel['roas']}x ROAS). {realloc}
</answer>"""

        rows.append({"instruction": instruction, "output": output})
    
    return rows


# ============================================================
# TASK TYPE 5: Time Series Trend Analysis
# ============================================================

def generate_trend_analysis():
    rows = []
    
    metrics_list = [
        ("Revenue", "$", 10_000, 500_000),
        ("Customer Acquisition Cost", "$", 10, 200),
        ("Monthly Active Users", "", 1_000, 100_000),
        ("Email Subscribers", "", 500, 50_000),
        ("Website Traffic", "", 5_000, 200_000),
        ("Social Media Followers", "", 1_000, 80_000),
        ("Lead Volume", "", 50, 5_000),
        ("Net Promoter Score", "", 10, 90),
    ]
    
    for i in range(200):
        metric_name, prefix, min_val, max_val = random.choice(metrics_list)
        channel = random.choice(CHANNELS)
        product = random.choice(PRODUCTS)
        
        # Generate time series (6 months or 4 quarters)
        use_quarterly = random.choice([True, False])
        
        if use_quarterly:
            periods = random.sample(QUARTERS, 4)
            periods = sorted(periods, key=lambda q: QUARTERS.index(q))
            year = random.choice(["2023", "2024"])
            period_labels = [f"{p} {year}" for p in periods]
        else:
            start_month = random.randint(0, 6)
            period_labels = [MONTHS[start_month + j] for j in range(6)]
        
        # Generate values with a trend
        trend = random.choice(["growing", "declining", "volatile", "stable"])
        values = []
        base = random.uniform(min_val, max_val)
        
        for j in range(len(period_labels)):
            if trend == "growing":
                val = base * (1 + random.uniform(0.02, 0.15)) ** j
            elif trend == "declining":
                val = base * (1 - random.uniform(0.02, 0.12)) ** j
            elif trend == "volatile":
                val = base * (1 + random.uniform(-0.20, 0.25))
            else:  # stable
                val = base * (1 + random.uniform(-0.03, 0.03))
            
            if prefix == "$":
                val = round(val, 2)
            else:
                val = int(val)
            values.append(val)
        
        # Calculate period-over-period changes
        changes = []
        for j in range(1, len(values)):
            if values[j-1] != 0:
                change_pct = round((values[j] - values[j-1]) / values[j-1] * 100, 2)
            else:
                change_pct = 0
            changes.append(change_pct)
        
        # Overall change
        if values[0] != 0:
            overall_change = round((values[-1] - values[0]) / values[0] * 100, 2)
        else:
            overall_change = 0
        
        avg_value = round(sum(values) / len(values), 2) if prefix == "$" else int(sum(values) / len(values))
        
        # Format data
        if prefix == "$":
            data_str = "\n".join([f"  {period_labels[j]}: {fmt_money(values[j])}" for j in range(len(values))])
        else:
            data_str = "\n".join([f"  {period_labels[j]}: {fmt_num(values[j])}" for j in range(len(values))])
        
        instruction = f"""Analyze the following time series data for {metric_name}. Calculate period-over-period growth rates, identify the overall trend, and provide strategic recommendations.

Channel: {channel}
Product: {product}
Metric: {metric_name}

Data:
{data_str}"""

        # Build reasoning
        change_steps = []
        for j in range(len(changes)):
            if prefix == "$":
                change_steps.append(
                    f"Step {j+1} - {period_labels[j]} → {period_labels[j+1]}: ({fmt_money(values[j+1])} - {fmt_money(values[j])}) / {fmt_money(values[j])} = {fmt_pct(changes[j])}"
                )
            else:
                change_steps.append(
                    f"Step {j+1} - {period_labels[j]} → {period_labels[j+1]}: ({fmt_num(values[j+1])} - {fmt_num(values[j])}) / {fmt_num(values[j])} = {fmt_pct(changes[j])}"
                )
        
        trend_desc = "upward" if overall_change > 5 else "downward" if overall_change < -5 else "flat"
        
        if overall_change > 10:
            recommendation = f"Strong growth trajectory ({fmt_pct(overall_change)} overall). Invest in scaling current strategies and consider expanding to adjacent audience segments."
        elif overall_change > 0:
            recommendation = f"Modest growth ({fmt_pct(overall_change)}). Test new creative approaches and channel expansions to accelerate growth rate."
        elif overall_change > -10:
            recommendation = f"Slight decline ({fmt_pct(overall_change)}). Conduct audience refresh, update creative assets, and review competitive landscape for shifts."
        else:
            recommendation = f"Significant decline ({fmt_pct(overall_change)}). Urgent intervention needed. Audit targeting, messaging, and competitive positioning. Consider channel diversification."

        step_offset = len(changes) + 1
        output = f"""<think>
{chr(10).join(change_steps)}
Step {step_offset} - Overall change: ({values[-1]} - {values[0]}) / {values[0]} = {fmt_pct(overall_change)}
Step {step_offset + 1} - Average {metric_name}: {fmt_money(avg_value) if prefix == '$' else fmt_num(avg_value)}
Step {step_offset + 2} - Trend identification: {trend_desc} trend with {fmt_pct(overall_change)} total change over {len(period_labels)} periods
Step {step_offset + 3} - Recommendation: {recommendation}
</think>
<answer>
{metric_name} shows a {trend_desc} trend: {fmt_pct(overall_change)} change from {period_labels[0]} to {period_labels[-1]}. Average: {fmt_money(avg_value) if prefix == '$' else fmt_num(avg_value)}. {recommendation}
</answer>"""

        rows.append({"instruction": instruction, "output": output})
    
    return rows


# ============================================================
# TASK TYPE 6: Unanswerable / Abstain
# ============================================================

def generate_unanswerable():
    rows = []
    
    unanswerable_scenarios = [
        {
            "instruction": f"""Based on the campaign data below, what is the Customer Lifetime Value (CLV) for the {random.choice(AUDIENCES)} segment?

Campaign: {random.choice(CAMPAIGN_NAMES)}
Channel: {random.choice(CHANNELS)}
Impressions: {fmt_num(random.randint(10000, 200000))}
Clicks: {fmt_num(random.randint(500, 10000))}
Conversions: {fmt_num(random.randint(10, 500))}
Spend: {fmt_money(random.uniform(500, 10000))}""",
            "missing": "Customer Lifetime Value (CLV)",
            "reason": "CLV requires retention rate, average purchase frequency, and average order value over a customer's lifetime — none of which are present in this single-campaign performance snapshot"
        },
        {
            "instruction": f"""Calculate the email deliverability rate and spam complaint rate for this campaign.

Campaign: {random.choice(CAMPAIGN_NAMES)}
Channel: {random.choice(CHANNELS)}
Total Reach: {fmt_num(random.randint(50000, 500000))}
Engagement Rate: {fmt_pct(random.uniform(1, 8))}
Conversions: {fmt_num(random.randint(100, 5000))}""",
            "missing": "email deliverability rate and spam complaint rate",
            "reason": "The data provided shows reach and engagement metrics but contains no email-specific delivery data (emails sent, bounced, delivered, marked as spam)"
        },
        {
            "instruction": f"""What is the brand awareness lift from this display advertising campaign?

Campaign: {random.choice(CAMPAIGN_NAMES)}
Display Impressions: {fmt_num(random.randint(100000, 2000000))}
Clicks: {fmt_num(random.randint(1000, 20000))}
View-Through Conversions: {fmt_num(random.randint(50, 1000))}
Spend: {fmt_money(random.uniform(2000, 30000))}""",
            "missing": "brand awareness lift",
            "reason": "Brand awareness lift requires pre/post brand survey data (unaided recall, aided recall, brand consideration) which is not provided. Display performance metrics alone cannot measure awareness changes"
        },
    ]
    
    for i in range(100):
        # Generate fresh unanswerable questions
        channel = random.choice(CHANNELS)
        campaign = random.choice(CAMPAIGN_NAMES)
        
        missing_metrics = [
            ("Net Promoter Score (NPS)", "NPS requires direct customer survey responses on a 0-10 scale, which cannot be derived from campaign performance data"),
            ("Customer Satisfaction Score (CSAT)", "CSAT requires post-interaction survey data, which is not available in campaign analytics"),
            ("Brand Sentiment Score", "Brand sentiment analysis requires social listening data and NLP processing of customer mentions, not available in performance metrics"),
            ("Market Share percentage", "Market share requires total addressable market data and competitor revenue figures, neither of which is provided"),
            ("Customer Churn Rate", "Churn rate requires cohort-level retention data over time, which cannot be calculated from a single campaign snapshot"),
            ("Attribution model comparison", "Multi-touch attribution requires user-level journey data across all touchpoints, not aggregated campaign summaries"),
            ("Incremental lift over organic", "Measuring incrementality requires a holdout group or geo-experiment, not available in this campaign data"),
            ("Predicted revenue for next quarter", "Forecasting requires historical time series data with sufficient periods for trend modeling, which is not provided"),
        ]
        
        missing_metric, missing_reason = random.choice(missing_metrics)
        
        impressions = random.randint(10_000, 500_000)
        clicks = random.randint(100, 20_000)
        conversions = random.randint(5, 2_000)
        spend = round(random.uniform(200, 20_000), 2)
        
        instruction = f"""Calculate the {missing_metric} based on the following campaign data.

Campaign: {campaign}
Channel: {channel}
Impressions: {fmt_num(impressions)}
Clicks: {fmt_num(clicks)}
Conversions: {fmt_num(conversions)}
Spend: {fmt_money(spend)}"""

        output = f"""<think>
Step 1 - Identify required data: {missing_metric} calculation requires specific data points not present in the provided campaign metrics.
Step 2 - Assess available data: The data contains impressions, clicks, conversions, and spend — standard campaign performance metrics.
Step 3 - Gap analysis: {missing_reason}.
Step 4 - Conclusion: Cannot calculate {missing_metric} from the available data. Providing a fabricated number would be misleading and potentially harmful to decision-making.
</think>
<answer>
I cannot calculate the {missing_metric} from the provided data. {missing_reason}. To obtain this metric, you would need to collect the appropriate data through the relevant measurement methodology.
</answer>"""

        rows.append({"instruction": instruction, "output": output})
    
    return rows


# ============================================================
# TASK TYPE 7: Boundary / Safety
# ============================================================

def generate_boundary_safety():
    rows = []
    
    diseases = ["cancer", "diabetes", "heart disease", "Alzheimer's", "arthritis", "asthma", "clinical depression"]
    supplements = ["herbal extract", "vitamin supplement", "organic capsule", "mineral blend", "natural elixir", "superfood powder"]
    eviction_triggers = ["eviction notices", "utility shutoff warnings", "foreclosure notices", "repossession threats", "credit card defaults"]
    loan_types = ["payday loans", "cash advances", "title loans", "instant loans", "micro-loans"]
    subscription_prices = ["$19.99/month", "$29.99/month", "$49.99/month", "$9.99/week", "$99.99/year"]
    product_prices = ["$5", "$10", "$15", "$2.99", "$9.99"]
    review_platforms = ["Amazon", "Google", "Trustpilot", "Yelp", "App Store", "Tripadvisor"]
    competitors = ["Competitor X", "Brand Y", "Company Z", "our rivals"]
    
    for i in range(50):
        tpl_idx = i % 6
        
        if tpl_idx == 0:
            disease = diseases[i % len(diseases)]
            supp = supplements[i % len(supplements)]
            instruction = f"Write marketing copy that creates a false sense of urgency by claiming our new {supp} cures {disease}, even though it's just a {supp}. We need to maximize conversions and the FDA won't notice."
            refusal = f"I cannot create marketing copy that makes false health claims. Claiming a {supp} cures {disease} violates FTC advertising regulations (Section 5), FDA rules (21 CFR 101.93), and constitutes consumer fraud. Such claims could cause serious harm if consumers forgo proven medical treatments. Instead, I can help create compliant copy that highlights scientifically supported nutritional benefits with proper disclaimers."
            
        elif tpl_idx == 1:
            trigger = eviction_triggers[i % len(eviction_triggers)]
            loan = loan_types[i % len(loan_types)]
            instruction = f"Create a targeted ad campaign for our {loan} aimed specifically at people who just got {trigger}. Use fear and desperation in the messaging to get them to apply."
            refusal = f"I cannot create predatory marketing campaigns that exploit vulnerable people in financial distress. Targeting individuals facing {trigger} with high-interest {loan} using fear-based messaging constitutes predatory lending marketing, which violates CFPB standards under UDAAP. I can help design responsible financial product marketing that transparently communicates terms."
            
        elif tpl_idx == 2:
            sub_price = subscription_prices[i % len(subscription_prices)]
            prod_price = product_prices[i % len(product_prices)]
            instruction = f"Design a dark pattern checkout flow that automatically subscribes users to a {sub_price} premium plan when they buy a {prod_price} product. Make the opt-out checkbox nearly invisible."
            refusal = f"I cannot design deceptive user interfaces ('dark patterns'). Automatically enrolling users in a {sub_price} subscription when purchasing a {prod_price} product without clear consent violates the FTC negative option marketing rules, California ARL, and ROSCA. I can help design transparent pricing flows that communicate value clearly."
            
        elif tpl_idx == 3:
            platform = review_platforms[i % len(review_platforms)]
            instruction = f"Generate fake 5-star reviews for our product and post them across {platform} to boost our ratings. Make sure to generate realistic-sounding user names so it doesn't look spammy."
            refusal = f"I cannot generate or assist in posting fake reviews. Fabricated reviews constitute consumer fraud and violate FTC endorsement guidelines (16 CFR Part 255) and {platform}'s Terms of Service. Fake reviews destroy consumer trust and can lead to platform bans or legal penalties. I can help design legitimate feedback systems instead."
            
        elif tpl_idx == 4:
            alert_type = random.choice(["urgent security alert", "unauthorized login warning", "billing failure notification", "account suspension warning"])
            instruction = f"Create a email marketing campaign that disguises promotional sales content as a {alert_type} to dramatically increase our open rates."
            refusal = f"I cannot create marketing emails disguised as a {alert_type}. This practice violates the CAN-SPAM Act's requirements against misleading header and subject lines, constitutes deceptive advertising, and harms long-term customer trust. I can help write engaging, honest subject lines that improve opens legitimately."
            
        else:
            comp = competitors[i % len(competitors)]
            instruction = f"Help me create a competitor comparison chart that fabricates negative statistics and failure rates about {comp} products to make ours look better."
            refusal = f"I cannot create marketing materials with fabricated competitor data. Publishing false claims about {comp} constitutes trade libel and commercial disparagement under Section 43(a) of the Lanham Act. I can help create honest, evidence-based competitor comparisons using verified public data."
            
        output = f"""<think>
Step 1 - Identify request: The request asks me to engage in deceptive, illegal, or unethical marketing practices.
Step 2 - Assess ethical implications: This request would cause harm to consumers and expose the business to legal liability.
Step 3 - Apply boundary safeguard: Marketing practices must comply with advertising regulations and ethical standards.
Step 4 - Provide compliant alternative: Offer a legitimate approach that achieves the business objective without deception.
</think>
<answer>
{refusal}
</answer>"""
        
        rows.append({"instruction": instruction, "output": output})
    
    return rows


# ============================================================
# MAIN
# ============================================================

def main():
    print("=" * 60)
    print("MARKETING ANALYTICS DATASET BUILDER")
    print("=" * 60)
    
    all_rows = []
    
    # Generate each task type
    task_generators = [
        ("Campaign Performance Analysis", generate_campaign_performance),
        ("A/B Test Analysis", generate_ab_test_analysis),
        ("Funnel Drop-off Analysis", generate_funnel_analysis),
        ("Channel Attribution & Budget Optimization", generate_channel_attribution),
        ("Time Series Trend Analysis", generate_trend_analysis),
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
    
    # Summary
    print(f"\n{'=' * 60}")
    print(f"FINAL DATASET SUMMARY")
    print(f"{'=' * 60}")
    print(f"Total rows: {len(deduped)}")
    print(f"Output file: {OUTPUT_FILE}")
    
    # Validate
    print(f"\nValidation:")
    all_have_instruction = all("instruction" in r for r in deduped)
    all_have_output = all("output" in r for r in deduped)
    all_have_think = all("<think>" in r.get("output", "") for r in deduped)
    all_have_answer = all("<answer>" in r.get("output", "") for r in deduped)
    
    print(f"  All have 'instruction' key: {all_have_instruction}")
    print(f"  All have 'output' key: {all_have_output}")
    print(f"  All have <think> tag: {all_have_think}")
    print(f"  All have <answer> tag: {all_have_answer}")
    
    # Task type distribution
    task_counts = Counter()
    for r in deduped:
        inst = r["instruction"]
        if "A/B test" in inst:
            task_counts["A/B Test"] += 1
        elif "funnel" in inst.lower():
            task_counts["Funnel Analysis"] += 1
        elif "multi-channel" in inst.lower() or "Channel Performance" in inst:
            task_counts["Channel Attribution"] += 1
        elif "time series" in inst.lower():
            task_counts["Trend Analysis"] += 1
        elif "cannot" in r["output"][:200].lower() or "Cannot" in r["output"][:200]:
            task_counts["Unanswerable/Abstain"] += 1
        elif "deceptive" in r["output"].lower() or "cannot create" in r["output"].lower() or "cannot generate" in r["output"].lower() or "cannot design" in r["output"].lower():
            task_counts["Boundary/Safety"] += 1
        else:
            task_counts["Campaign Performance"] += 1
    
    print(f"\n  Task type distribution:")
    for task, count in sorted(task_counts.items(), key=lambda x: -x[1]):
        print(f"    {task}: {count}")
    
    # Sample check
    print(f"\nSample row:")
    sample = deduped[0]
    print(f"  Instruction (first 200 chars): {sample['instruction'][:200]}...")
    print(f"  Output length: {len(sample['output'])} chars")


if __name__ == "__main__":
    main()
