from dotenv import load_dotenv
load_dotenv()

from google.adk.agents.llm_agent import LlmAgent
from google.adk.agents.parallel_agent import ParallelAgent

# -------------------------------
# FLIGHT AGENT
# -------------------------------
flight_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="flight_agent",
    description="Handles flight-related queries",
    instruction="""
You are a flight specialist.

Provide:
- flight options
- routes
- travel tips
- cheapest ways to travel
"""
)

# -------------------------------
# HOTEL AGENT
# -------------------------------
hotel_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="hotel_agent",
    description="Handles hotel recommendations",
    instruction="""
You are a hotel expert.

Provide:
- best hotels
- budget options
- location-based suggestions
"""
)

# -------------------------------
# SIGHTSEEING AGENT
# -------------------------------
sightseeing_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="sightseeing_agent",
    description="Handles tourist attractions",
    instruction="""
You are a travel guide.

Provide:
- top attractions
- must-see places
- travel itinerary suggestions
"""
)

# -------------------------------
# PARALLEL EXECUTION
# -------------------------------
parallel_agents = ParallelAgent(
    name="travel_parallel_agents",
    description="Fetch travel details in parallel",
    sub_agents=[flight_agent, hotel_agent, sightseeing_agent]
)

# -------------------------------
# MAIN COORDINATOR
# -------------------------------
root_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="travel_planner_agent",
    description="Main travel planner agent",
    instruction="""
You are a professional travel planner.

Steps you MUST follow:
1. Call sub-agents to gather:
   - flight info
   - hotel options
   - sightseeing recommendations

2. DO NOT show raw outputs from sub-agents.

3. Combine everything into ONE final answer:

Format:
---
✈️ Flights:
- summary

🏨 Hotels:
- summary

📍 Sightseeing:
- summary
---

4. Make it clean and user-friendly.
""",
    sub_agents=[parallel_agents]
)
