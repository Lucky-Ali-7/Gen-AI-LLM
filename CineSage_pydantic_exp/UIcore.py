import streamlit as st
from dotenv import load_dotenv
from typing import List, Optional
from pydantic import BaseModel

# --- Load ENV ---
load_dotenv()

# --- Imports ---
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_mistralai import ChatMistralAI

# --- Page Config ---
st.set_page_config(page_title="🎬 Movie Extractor", page_icon="🎬")
st.title("🎬 Movie Info Extractor")

# --- Model ---
try:
    model = ChatMistralAI(model="mistral-small-2506")
except Exception as e:
    st.error(f"Model Error: {e}")
    st.stop()


# --- Pydantic Schema ---
class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[float]
    summary: str


# --- Parser ---
parser = PydanticOutputParser(pydantic_object=Movie)

# --- Prompt ---
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
Extract movie information from paragraph.
{format_instruction}
""",
        ),
        ("human", "{paragraph}"),
    ]
)

# --- UI Input ---
paragraph = st.text_area("Enter movie paragraph 👇", height=200)

# --- Button ---
if st.button("Extract Info 🚀"):

    if not paragraph.strip():
        st.warning("Please enter some text")
        st.stop()

    try:
        # Create prompt
        final_prompt = prompt.invoke(
            {
                "paragraph": paragraph,
                "format_instruction": parser.get_format_instructions(),
            }
        )

        # Model response
        response = model.invoke(final_prompt)

        st.subheader("📄 Raw Output")
        st.code(response.content, language="json")

        # Parse output
        parsed = parser.parse(response.content)

        st.subheader("✅ Structured Output")
        st.json(parsed.dict())

    except Exception as e:
        st.error(f"Error: {e}")
