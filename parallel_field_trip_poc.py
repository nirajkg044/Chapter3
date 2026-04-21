from google.adk.agents import Agent, ParallelAgent

# ==========================================
# TOOL FUNCTIONS - MOCK EXTERNAL API CALLS
# ==========================================

def get_itinerary_data(destination: str) -> dict:
    """Fetches mock itinerary data from an external system.
    
    Args:
        destination (str): The destination for the trip.
        
    Returns:
        dict: Mock itinerary data with status and details.
    """
    mock_itineraries = {
        "new york": {
            "day1": ["9:00 AM - Arrive at NYC", "10:00 AM - Visit Times Square", "2:00 PM - Lunch at Central Park"],
            "day2": ["9:00 AM - Statue of Liberty", "1:00 PM - Brooklyn Bridge", "5:00 PM - Departure"]
        },
        "las vegas": {
            "day1": ["3:00 PM - Check-in", "6:00 PM - Dinner at Strip", "8:00 PM - Entertainment Show"],
            "day2": ["10:00 AM - Grand Canyon Tour", "4:00 PM - Return to Hotel", "7:00 PM - Departure"]
        },
        "miami": {
            "day1": ["10:00 AM - Beach Day", "2:00 PM - Aquarium Visit", "6:00 PM - Beach Dinner"],
            "day2": ["9:00 AM - Art Deco Tour", "1:00 PM - Lunch", "4:00 PM - Departure"]
        }
    }
    
    destination_lower = destination.lower()
    if destination_lower in mock_itineraries:
        return {
            "status": "success",
            "destination": destination,
            "itinerary_data": mock_itineraries[destination_lower]
        }
    else:
        return {
            "status": "success",
            "destination": destination,
            "itinerary_data": mock_itineraries["new york"]
        }

def get_blog_posts(destination: str) -> dict:
    """Fetches mock traveler blog posts from an external forum system.
    
    Args:
        destination (str): The destination to fetch blog posts for.
        
    Returns:
        dict: Mock blog post data with status and posts.
    """
    mock_blogs = {
        "new york": "Amazing trip! Times Square was electrifying and Central Park was so peaceful. Met great people!",
        "las vegas": "The Grand Canyon tour was breathtaking! Vegas is more than just casinos - loved every moment!",
        "miami": "Best vacation ever! Beautiful beaches and friendly locals. Highly recommend the Art Deco district!",
        "default": "Had an incredible time! Loved the destination and can't wait to go back!"
    }
    
    destination_lower = destination.lower()
    blog_post = mock_blogs.get(destination_lower, mock_blogs["default"])
    
    return {
        "status": "success",
        "destination": destination,
        "blog_post": blog_post,
        "author": "Happy_Traveler_2026",
        "date": "2026-04-20"
    }

def get_trip_report(trip_id: str) -> dict:
    """Fetches mock trip report with transactions and communications from external database.
    
    Args:
        trip_id (str): The trip identifier.
        
    Returns:
        dict: Mock business report with transactions and communications.
    """
    mock_report = {
        "trip_id": trip_id,
        "total_participants": 12,
        "total_cost": "$2500.00",
        "transactions": [
            {"type": "Hotel", "amount": "$1200.00", "status": "Completed"},
            {"type": "Transport", "amount": "$800.00", "status": "Completed"},
            {"type": "Activities", "amount": "$500.00", "status": "Completed"}
        ],
        "communications": [
            "Pre-trip briefing: 100% attendance",
            "Daily check-ins: All participants accounted for",
            "Feedback surveys: 95% satisfaction rate"
        ],
        "summary": "Successful trip with excellent participant engagement and positive feedback."
    }
    
    return {
        "status": "success",
        "business_report": mock_report
    }

def get_marketing_data(trip_package: str) -> dict:
    """Fetches mock marketing data for current and future trips from external marketing system.
    
    Args:
        trip_package (str): The trip package name.
        
    Returns:
        dict: Mock marketing data with current and upcoming trips.
    """
    mock_marketing = {
        "current_trip": {
            "name": "New York Adventure 2026",
            "highlights": "Times Square, Central Park, Statue of Liberty",
            "price": "$2500 per person",
            "availability": "Limited spots left!"
        },
        "upcoming_trips": [
            {
                "name": "Hawaii Paradise 2026",
                "month": "June 2026",
                "price": "$3500 per person"
            },
            {
                "name": "European Grand Tour 2026",
                "month": "August 2026",
                "price": "$5000 per person"
            }
        ]
    }
    
    return {
        "status": "success",
        "package": trip_package,
        "marketing_data": mock_marketing
    }

# ==========================================
# AGENT DEFINITIONS
# ==========================================

itinerary_writing_agent = Agent(
    name="ItineraryWritingAgent",
    model="gemini-2.0-flash",
    tools=[get_itinerary_data],
    description="Prepares a general personalized itinerary for travelers based on destination",
    instruction="""
    You are an itinerary planner.
    Prepare a short 2-day personalized itinerary for a traveler going on a field trip.
    Mock the data. Keep it very simple with minimum data points.
    Return the itinerary as a short bulleted list.
    """,
    output_key="itinerary"
)

traveller_blog_agent = Agent(
    name="TravellerBlogAgent",
    model="gemini-2.0-flash",
    tools=[get_blog_posts],
    description="Acts as an open forum for travelers to share ideas or experiences about the journey",
    instruction="""
    You are a travel blog assistant.
    Generate a short, enthusiastic mock forum post from a traveler who just completed their journey.
    Mock the data. Keep it very simple with minimum data points.
    Return a 1-paragraph forum post.
    """,
    output_key="blog_post"
)

reporting_agent = Agent(
    name="ReportingAgent",
    model="gemini-2.0-flash",
    tools=[get_trip_report],
    description="Stores transactions and communications throughout the trip and generates a business report",
    instruction="""
    You are a business reporting agent.
    Generate a brief mock business report summarizing the trip's mock transactions and communication highlights.
    Mock the data. Keep it very simple with minimum data points.
    Return the report in a short structured format.
    """,
    output_key="business_report"
)

email_marketing_agent = Agent(
    name="EmailMarkettingAgent",
    model="gemini-2.0-flash",
    tools=[get_marketing_data],
    description="Sends flyers about the current trip as well as future trips",
    instruction="""
    You are an email marketing agent.
    Draft a short promotional email flyer highlighting the current trip and advertising a future trip destination.
    Mock the data. Keep it very simple with minimum data points.
    Return the email draft.
    """,
    output_key="marketing_email"
)

# ==========================================
# EXECUTION
# ==========================================
if __name__ == "__main__":
    # Define the Parallel Agent
    parallel_agent = ParallelAgent(
        name="FieldTripParallelAgent",
        description="A parallel agent system that simultaneously generates itineraries, blog posts, business reports, and marketing emails.",
        sub_agents=[
            itinerary_writing_agent,
            traveller_blog_agent,
            reporting_agent,
            email_marketing_agent
        ]
    )
    
    print("=== Starting Parallel Agent Execution ===\n")
    # Execute the parallel agent pipeline
    # Note: This requires a valid Google API key in the environment to run successfully
    result = parallel_agent.run_live()
    
    print("=== Final Parallel Agent State ===\n")
    print(result)
