# Invoice Info Extractor

A command-line assistant that reads seller details from an invoice image with a local vision model. You chat with it in the terminal: give it the path of an invoice image, or ask any other question.

## How it works

- `main.py` builds a LangChain agent (`create_agent`) around a local [Ollama](https://ollama.com) model, `qwen3.5:9b` (temperature 0).
- The agent has one tool, `extract_seller_info(image_path)`. It converts the image to a base64 JPEG, sends it to the model, and asks for a JSON object with the seller's `name`, `address`, `tax_id` and `iban`. (The `SellerInfo` Pydantic class describes these fields.)
- If your message is an image path, the agent uses the tool. Otherwise it answers directly. The conversation history is kept while the program runs.
- `invoice.jpg` is a sample invoice you can try.

## Setup

```bash
ollama pull qwen3.5:9b
pip install -r requirements.txt     # langchain-ollama, langchain-core, langchain, pillow, pydantic
```

## Run

```bash
python main.py
```

Then type `invoice.jpg` (or any image path), or a question. Type `exit` to quit.
