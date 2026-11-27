import streamlit as st
import os
from crewai import Agent, Task, Crew, Process

# --- 1. Page Configuration ---
st.set_page_config(page_title="Market Research AI", page_icon="📊")
st.title("📊 AI Market Research Team")
st.write("Enter a product or industry below, and our team of 4 AI agents will generate a report.")

# --- 2. Local LLM Configuration (Ollama) ---
os.environ["OPENAI_API_BASE"] = "http://localhost:11434/v1"
os.environ["OPENAI_API_KEY"] = "ollama"
os.environ["OPENAI_MODEL_NAME"] = "llama3.2:1b"

# --- 3. User Input ---
topic = st.text_input("What market do you want to research?", placeholder="e.g., Smartwatches, Electric Cars, Coffee Shops...")

# --- 4. The Start Button ---
if st.button("🚀 Start Research") and topic:
    with st.spinner(f"Agents are researching the {topic} market. This takes a few minutes..."):
        
        # Define Agents
        researcher = Agent(
            role="Market Research Specialist",
            goal=f"Research the {topic} market and identify facts, customer needs, and market characteristics.",
            backstory="You are an experienced market researcher.",
            verbose=False
        )
        
        competitor_analyst = Agent(
            role="Competitor Analysis Specialist",
            goal=f"Identify important competitors in the {topic} market, their positioning, strengths, and weaknesses.",
            backstory="You specialize in competitive analysis.",
            verbose=False
        )
        
        trend_analyst = Agent(
            role="Market Trends Analyst",
            goal=f"Identify important market trends and emerging opportunities in the {topic} market.",
            backstory="You analyze industry trends.",
            verbose=False
        )
        
        report_writer = Agent(
            role="Market Research Report Writer",
            goal=f"Combine research findings into a brief, decision-ready report about the {topic} market.",
            backstory="You are an experienced business writer.",
            verbose=False
        )

        # Define Tasks
        research_task = Task(
            description=f"Research the {topic} market. Identify market characteristics, major customer segments, important use cases, and customer needs.",
            expected_output="A structured overview of the market.",
            agent=researcher
        )
        
        competitor_task = Task(
            description=f"Analyze major competitors in the {topic} market. Identify their main products, target users, strengths, and weaknesses.",
            expected_output="A structured competitor analysis.",
            agent=competitor_analyst
        )
        
        trend_task = Task(
            description=f"Analyze current and emerging trends in the {topic} market.",
            expected_output="A structured trend analysis.",
            agent=trend_analyst
        )
        
        report_task = Task(
            description=f"Using the outputs from the other agents, create a brief professional market research report about the {topic} market. Keep it under 300 words.",
            expected_output="A brief professional report.",
            agent=report_writer
        )

        # Create the Crew
        crew = Crew(
            agents=[researcher, competitor_analyst, trend_analyst, report_writer],
            tasks=[research_task, competitor_task, trend_task, report_task],
            process=Process.sequential,
            verbose=False 
        )

        # Run the Crew
        result = crew.kickoff()

        # --- 5. Display the Result ---
        st.success(f"✅ Research Complete for {topic}!")
        st.markdown("### 📝 Final Report")
        st.write(result)