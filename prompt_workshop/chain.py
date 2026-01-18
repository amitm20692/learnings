import json




def create_market_analysis_prompt(industry: str, timeframe: str, data_focus: str) -> str:
    """
    Generates a market trend analysis prompt for generative AI.
    Args:
        industry (str): The industry to analyze.
        timeframe (str): The period for analysis (e.g., "2020-2023").
        data_focus (str): The key metrics to focus on (e.g., "growth rate, customer demographics, competitor activity").
    Returns:
        str: A formatted prompt for generative AI use.
    """
    return (
        f"You are a market analyst. Analyze the main trends for the {industry} industry from {timeframe}, "
        f"with special attention to these data points: {data_focus}. "
        "Summarize three key trends, provide supporting statistics, and give a short forecast."
    )

def create_competitor_comparison_prompt(comp1: str, comp2: str, category: str) -> str:
    """
    Generates a competitor comparison prompt. 
    Args:
        comp1 (str): Name of first competitor.
        comp2 (str): Name of second competitor.
        category (str): The product/service segment to compare.
    Returns:
        str: A formatted competitor comparison prompt.
    """
    return (
        f"Compare {comp1} and {comp2} focusing on {category}. "
        "List three strengths and three weaknesses for each company related to this category."
    )

def create_swot_prompt(company: str, market: str) -> str:
    """
    Generate a SWOT (Strengths, Weaknesses, Opportunities, Threats) analysis prompt.
    Args:
        company (str): The company to analyze.
        market (str): The market context (e.g., "North American SaaS").
    Returns:
        str: A prompt for SWOT analysis.
    """
    return (
        f"Conduct a SWOT analysis for {company} in the {market} market. "
        "Present the results as a JSON object with keys: strengths, weaknesses, opportunities, threats."
    )

def create_exec_summary_prompt(subject: str, max_words: int = 150) -> str:
    """
    Generate an executive summary prompt with optional maximum length.
    Args:
        subject (str): Subject of the report.
        max_words (int, optional): Maximum word count.
    Returns:
        str: Prompt formatted for executive summary.
    """
    return (
        f"Write an executive summary of the following report topic: '{subject}'. "
        f"The summary must be actionable and under {max_words} words. Highlight key findings, recommendations, and impacts."
    )

def safe_prompt_chain(industry, timeframe, data_points, comp1, comp2, category, market, subject):
    try:
        # Step 1: Market trend analysis
        market_prompt = create_market_analysis_prompt(industry, timeframe, data_points)
        # Example AI output (simulate with string for now):
        market_ai_result = '{"trend1": "Growth in online sales", "trend2": "Increased competition", "trend3": "Price sensitivity"}'

        # Step 2: Competitor comparison
        comp_prompt = create_competitor_comparison_prompt(comp1, comp2, category)
        # Example AI output (simulate with string for now):
        comp_ai_result = '{"companyA": {"strengths": ["Strong brand", "Wide reach"], "weaknesses": ["High cost"]}, "companyB": {"strengths": ["Low price"], "weaknesses": ["Limited reach"]}}'

        # Step 3: SWOT analysis
        swot_prompt = create_swot_prompt(comp1, market)
        # Example AI output (simulate with string for now):
        swot_ai_result = '{"strengths": ["Reputation"], "weaknesses": ["Outdated tech"], "opportunities": ["Emerging markets"], "threats": ["New entrants"]}'

        # Step 4: Generate executive summary
        exec_summary_prompt = create_exec_summary_prompt(subject)
        # In a real scenario, this would prompt an AI with the prior chained results.
        exec_summary_ai_result = "The {industry} market shows fast growth and strong competition. Our main competitor, {comp2}, leads in cost-efficiency."

        results = {
            "market_analysis": json.loads(market_ai_result),
            "competitor_comparison": json.loads(comp_ai_result),
            "swot": json.loads(swot_ai_result),
            "executive_summary": exec_summary_ai_result
        }
        return results
    except Exception as e:
        print(f"Error during prompt chaining: {e}")
        return None

def create_swot_prompt_with_fewshot(company, market):
    sample_output = '{"strengths": ["brand recognition"], "weaknesses": ["limited locations"], "opportunities": ["growing tourism"], "threats": ["rising costs"]}'
    return (
        f"Conduct a SWOT analysis for {company} in {market}. "
        f"Present results in this JSON format: {sample_output}"
    )

def validate_json_output(output: str) -> bool:
    try:
        data = json.loads(output)
        return all(key in data for key in ["strengths", "weaknesses", "opportunities", "threats"])
    except Exception:
        return False

if __name__ == "__main__":
    # Example call:
    report = safe_prompt_chain(
        "Hospitality", "2022-2023", "growth rate, digital bookings, customer segments",
        "HotelChainA", "HotelChainB", "customer experience", "North America", "Midmarket hotel segment dynamics"
    )
    print(report)

    v1 = create_swot_prompt("HotelChainA", "Europe")
    print("SWOT Prompt without few-shot:\n", v1)
    v2 = create_swot_prompt_with_fewshot("HotelChainA", "Europe")
    print("SWOT Prompt with few-shot:\n", v2)