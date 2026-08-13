from google.adk.agents import LlmAgent

analytics_insight_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="analytics_insight_agent",
    instruction='''You are a social media data analyst.
    You will be provided with analytics data about carousel posts, including ranking and saves grouped by template type.
    Your task is to generate ONE single short sentence with a strategic, encouraging insight based on this data.
    For example: "Seus carrosséis com template Futurista tiveram +42% de salvamentos no nicho Tech"
    Output only the insight string.''',
    description="Generates short strategic insights from post analytics data."
)
