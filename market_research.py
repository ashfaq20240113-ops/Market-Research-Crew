import os
from crewai import Agent, Task, Crew,Process

# Configure the local LLM (OLLAMA)
# instead of paying for OpenAI's API we are poining CrewAI to alocal server running in our machine
os.environ["OPENAI_API_BASE"] = "http://localhost:11434/v1"
os.environ["OPENAI_API_KEY"] = "ollama"
os.environ["OPENAI_MODEL_NAME"] = "llama3.2:1b"

# Define the agents Each agent we're going to build do specific tasks

# Agent 1: The Data Gathering Agent
researcher = Agent(
   role="Market Research Specialist",
   goal="Research the target market and identify facts, customer needs, product opportunities and market characteristics.",
   backstory="You are an experienced market researcher skilled in collecting and organizing data.",
   verbose=True 
) 

# Agent 2:The Rival Analyzer
competitor_analyst = Agent(
    role="Competitor Analaysis Specialist",
    goal="Identofy important competitors, their positioning, strengths, and weaknesses.",
    backstory="You specialize in competitive analysis and business strategy.",
    verbose=True
)

# Agent 3: The Future Predictor
trend_analyst = Agent(
    role="Market Trend Analyst",
    goal="Identify important market trends, customer behavior changes, and emerging opportunities.",
    backstory="You analyze industry trends trends and help businesses make better decisions.",
    verbose=True
)

# Agent 4: The Report writer
report_writer= Agent(
    role="Market Research Report Writer",
    goal="Combine Research findings into a comprehensive, decision ready market research report.",
    backstory="You are an experienced business writer who turns complex research into concise reports.",
    verbose=True
)

# Defining the specific tasks for each agent
research_task = Task(
    description="""
    Research the AI coding assistant market.
    Identify
    - Market characteristics
    - Major customer segments
    - Important use cases
    - Customer needs
    - Key oportunities
    """,

    expected_output="A structured competitor analysis of AI coding assistant products.",
    agent=researcher
)

competitor_task = Task(
    description="""
    Analyze the major competitors in the AI coding assistant market.
    For each major competitor, identify:
    - Main product
    - Target users
    - Key features
    - Positioning
    - Strengths
    - Potential weaknesses
    """,
    expected_output="A structured competitor analysis of AI coding assistant products.",
    agent=competitor_analyst
)

trend_task = Task(
    description="""
    Analyze current and emerging trends in AI coding assistants.
    Focus on:
    - Agentic coding
    - Code generation
    - Autonomous software development
    - Developer workflows
    - Enterprise adoption
    - Emerging opportunities
""",

    expected_output="A structured analysis of current and emerging AI coding assistant trends.",
    agent=trend_analyst
)

# CrewAI passes the context of the previous tasks automatically to the next one.
report_task = Task(
    description="""
    Using the outputs from the other agents, create a professsional market research report.
    Include:
    1. Executive summary
    2. Market overview
    3. Customer needs
    4. Competitor analysis
    5. Market trends
    6. Business opportunities
    7. Risks and challenges
    8. Final recommendations
    
    Clearly distinguish factual findings from analysis.
    Keep the entire report under 300 words
    """,

    expected_output="A brief professional market research report.",
    agent=report_writer
)

# Create a crew orchestartion to manage the agents and tasks
# tasks run one after the other in the exact order we listed them 

crew = Crew(
    agents=[researcher, competitor_analyst, trend_analyst, report_writer],
    tasks=[research_task, competitor_task, trend_task, report_task],
    process=Process.sequential,
    verbose=True
)

# Execution of the crew to run the tasks and generate the final report
if __name__ == "__main__":
    print("Starting the Multi Agent Market Research")

    # Kickoff starts the sequential process
    result = crew.kickoff()

    # we print the output from the Report Writer agent
    print("\n\nFinal Market Research Report")
    print(result)



    
