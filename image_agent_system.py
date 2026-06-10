import os
from crewai import Agent, Task, Crew, LLM
from crewai.tools import tool
from google import genai

# ==============================
# Load API Key
# ==============================
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("❌ GEMINI_API_KEY not found")

client = genai.Client(api_key=api_key)

# ==============================
# Gemini LLM for CrewAI Agents
# ==============================
gemini_llm = LLM(
    model="gemini/gemini-2.5-flash",
    api_key=api_key
)

# ==============================
# Tools
# ==============================

@tool
def enhance_prompt(prompt: str) -> str:
    """Enhance user prompt into a cinematic image prompt."""
    res = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=f"Improve this image prompt:\n{prompt}"
    )
    return res.text


@tool
def generate_image(prompt: str) -> str:
    """Generate an image using Imagen-4 and save output.png."""
    res = client.models.generate_images(
        model="models/imagen-4.0-generate-001",
        prompt=prompt,
        config={"number_of_images": 1}
    )

    img_bytes = res.generated_images[0].image.bytes

    with open("output.png", "wb") as f:
        f.write(img_bytes)

    return "✅ Image saved as output.png"


# ==============================
# Agents (Gemini-powered)
# ==============================

prompt_agent = Agent(
    role="Prompt Engineer",
    goal="Create the best AI image prompt",
    backstory="Expert prompt designer for AI art models",
    tools=[enhance_prompt],
    llm=gemini_llm,
    verbose=True
)

image_agent = Agent(
    role="Image Generator",
    goal="Generate final image using Imagen",
    backstory="Specialist in AI image generation",
    tools=[generate_image],
    llm=gemini_llm,
    verbose=True
)

# ==============================
# Tasks
# ==============================

user_prompt = input("\n🎨 Enter your image idea: ")

task1 = Task(
    description=f"Enhance this prompt: {user_prompt}",
    agent=prompt_agent,
    expected_output="Enhanced AI image prompt"
)

task2 = Task(
    description="Generate an image using the enhanced prompt",
    agent=image_agent,
    expected_output="output.png saved"
)

# ==============================
# Crew Run
# ==============================

crew = Crew(
    agents=[prompt_agent, image_agent],
    tasks=[task1, task2],
    verbose=True
)

result = crew.kickoff()

print("\n============================")
print("🎉 DONE!")
print(result)
print("📌 Image saved: output.png")
print("============================")
