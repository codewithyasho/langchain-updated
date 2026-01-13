# creating a agent with pydantic structured output that resturns all the movie details according to the pydantic Movie class defined below

from dataclasses import dataclass
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.agents import create_agent
from pydantic import BaseModel, Field
from langchain.tools import tool
from dotenv import load_dotenv
load_dotenv()

# ---------------- Pydantic Schema ----------------

# pydantic Movie class


class Movie(BaseModel):
    Name: str = Field(description="The Name of the movie")
    Year: int = Field(description="The year the movie was released")
    Director: str = Field(description="The director of the movie")
    Cast: list[str] = Field(description="List of top 3 actors in the movie")
    Songs: list[str] | None = Field(
        None, description="List of top 3 songs in the movie")
    Genres: list[str] = Field(description="List of genres of the movie")
    A_rated: bool | None = Field(
        None, description="Whether the movie is A rated or the presence of content such as violence, sexual scenes, pornographic content and drug use. ")
    Rating: float = Field(description="The IMDB rating of the movie out of 10")
    Budget: float | None = Field(
        None, description="The movie Budget in Indian crores")
    Gross_collection: float | None = Field(
        None, description="The net gross collection of the movie")
    Blockbuster: bool | None = Field(
        None, description="Whether the movie is Blockbuster or not")
    Flop: bool | None = Field(
        None, description="Whether the movie is Flop or not")


# ---------------- Movie using dataclass ----------------


# @dataclass
# class Movie:
#     Name: str
#     Year: int
#     Director: str
#     Cast: list[str]
#     Songs: list[str] | None
#     Genres: list[str]
#     A_rated: bool | None
#     Rating: float
#     Budget: float | None
#     Gross_collection: float | None
#     Blockbuster: bool | None
#     Flop: bool | None


# ---------------- Tool ----------------

# web search tool
@tool(description="Useful for when you need to answer questions about the latest recent movies.")
def web_search(query: str) -> str:
    """
    Movie search tool.
    """

    google_search = GoogleSerperAPIWrapper()
    result = google_search.run(query)
    return result


# --------------- Agent ----------------

agent = create_agent(
    model="groq:llama-3.1-8b-instant",
    system_prompt="You are a helpul assistant.",
    # tools=[web_search],
    response_format=Movie,
)


# --------------- Run ----------------

response = agent.invoke({
    "messages": [
        {"role": "user", "content": "Tell me about the movie - baahubali ."}
    ]
})

# pydantic structured output
print(response["messages"][-1].content)
