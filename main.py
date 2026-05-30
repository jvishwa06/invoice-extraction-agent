from langchain_ollama import ChatOllama
from langchain.messages import HumanMessage
from langchain_core.tools import tool
from langchain.agents import create_agent
from pydantic import BaseModel
import base64
from io import BytesIO
from PIL import Image

class SellerInfo(BaseModel):
    name: str
    address: str
    tax_id: str
    iban: str

def convert_to_base64(image_path: str) -> str:
    """Convert image file to base64 string."""
    pil_image = Image.open(image_path)
    buffered = BytesIO()
    pil_image.save(buffered, format="JPEG")
    img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")
    return img_str

@tool
def extract_seller_info(image_path: str) -> str:
    """Extract seller information from invoice image. Use this when given an image path."""
    try:
        image_b64 = convert_to_base64(image_path)
                
        message = HumanMessage(content=[
            {"type": "image_url", "image_url": f"data:image/jpeg;base64,{image_b64}"},
            {"type": "text", "text": """Extract seller information from the invoice and return ONLY a JSON object with these fields:
            {
                "name": "seller name",
                "address": "seller address",
                "tax_id": "seller tax id",
                "iban": "seller iban"
            }"""}
        ])
        
        result = llm.invoke([message])

        return result.content
        
    except Exception as e:
        return f"Error: {str(e)}"

llm = ChatOllama(model="qwen3.5:9b", temperature=0)

system_prompt = """You are a helpful assistant that can answer questions and extract information from invoices.
If the user provides an image path, use the extract_seller_info tool to extract seller information.
For other questions, answer directly."""

agent = create_agent(model=llm,tools = [extract_seller_info],system_prompt=system_prompt)

messages = []

print("Ask questions or provide image path")
print("Type 'exit' to quit\n")

while True:
    user_input = input("You: ").strip()
    
    if user_input.lower() == "exit":
        print("Goodbye!")
        break
    
    if not user_input:
        continue
    
    try:
        messages.append(HumanMessage(content=user_input))
        
        result = agent.invoke({"messages": messages})
        messages = result["messages"]
        
        print(f"\nAssistant: {result['messages'][-1].content}\n")
    except Exception as e:
        print(f"\nError: {str(e)}\n")