from langchain_google_genai import ChatGoogleGenerativeAI
model = "gemini-3.5-flash-lite"
api_key ="AQ.Ab8RN6J-PvxIeLP6a7B0eYR3b4aQdVcpAr0ag_dW0sILaJZRGQ"
temperature = 0.1

llm= ChatGoogleGenerativeAI(
        model=model,
        google_api_key=api_key,
        temperature=temperature,
        max_retries=2,  # helps with occasional free-tier rate limits
    )

response = llm.invoke("""Act as an expert South Indian cultural, business, and agricultural market research analyst. Analyze the cultural, business, and harvesting sentiment for the upcoming Sankranthi festival in January 2027 across Andhra Pradesh, Telangana, Tamil Nadu, Kerala, and Karnataka.

**Subtasks:**

a. Identify major business regions, commercial hubs, shopping centres, wholesale markets, agricultural trading centres, and tourism destinations across Andhra Pradesh, Telangana, Tamil Nadu, Kerala, and Karnataka relevant to the upcoming Sankranthi festival.

b. Identify reliable websites, government portals, agricultural market platforms, business news sources, retail research websites, and tourism portals providing cultural, business, consumer spending, retail demand, harvesting, crop production, and commodity price information for the identified regions.

c. Analyze and consolidate regional cultural, business, and harvesting sentiment by classifying each as Positive, Neutral, or Negative, supported by evidence, source URLs, publication dates, sentiment scores from 0 to 100, confidence levels, opportunities, and challenges.

d. Convert all findings into valid, well-structured JSON containing state-wise and region-wise analysis, business regions, data sources, sentiment classifications, scores, evidence, confidence levels, opportunities, risks, and consolidated conclusions.

**Technical and Evaluation Requirements:**

1. Task Completeness: Cover all five South Indian states and complete all four subtasks with relevant regional findings.
2. Secure Coding: Protect API keys using environment variables and a .env file, exclude sensitive files through .gitignore, and never expose credentials in source code or GitHub.
3. Code Modularity: Organize the Python project into separate modules for prompts, schemas, research logic, configuration, and main execution.
4. Error Handling: Implement input validation, logging, exception handling, retry mechanisms, and proper handling of unavailable or incomplete data.
5. Correct LangChain API Usage: Use the appropriate LangChain Google Gemini integration, structured output with Pydantic models, and valid JSON serialization.

Use reliable and verifiable sources for research, never fabricate information, URLs, dates, or sentiment scores, distinguish verified facts from predictions, and represent unavailable information as null. Include source references and confidence levels for each regional finding. Implement the solution using Python, LangChain, and Google Gemini, and save the final consolidated results as a valid JSON file.
""")

print("Type of response :", type(response).__name__)  # AIMessage
print("Answer           :", response.content)
print("Token usage      :", response.usage_metadata)