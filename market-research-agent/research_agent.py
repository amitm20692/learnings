import os
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

API_KEY     = os.environ["OPENAI_API_KEY"]
ENDPOINT    = os.environ["OPENAI_ENDPOINT"]  # e.g., https://<resource>.cognitiveservices.azure.com/
DEPLOYMENT  = os.environ.get("OPENAI_DEPLOYMENT", "gpt-4.1")
API_VERSION = os.environ.get("OPENAI_API_VERSION", "2024-12-01-preview")

def normalize_endpoint(ep: str) -> str:
    # Accepts either base host or full REST path; returns base host with trailing slash.
    base = ep.split("?", 1)[0]
    if "/openai/" in base:
        base = base.split("/openai/", 1)[0]
    if not base.endswith("/"):
        base += "/"
    return base

client = AzureOpenAI(
    api_key=API_KEY,
    api_version=API_VERSION,
    azure_endpoint=normalize_endpoint(ENDPOINT),
)

def chat(prompt: str, stream: bool = False, max_tokens: int = 500, temperature: float = 0.3):
    """
    Calls Chat Completions on your Azure deployment.
    model=<deployment_name> is REQUIRED for Azure (not the base model name).
    """
    resp = client.chat.completions.create(
        model=DEPLOYMENT,  # deployment name in Azure AI Foundry (e.g., "gpt-4o" or "gpt-4o-2024-11-20")
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        max_tokens=max_tokens,
        stream=stream,
    )

    if stream:
        print("\n--- streaming start ---")
        for chunk in resp:
            # Some chunks are heartbeats or have no choices; skip them safely.
            if not getattr(chunk, "choices", None):
                continue

            choice = chunk.choices[0]

            # New tokens usually arrive in delta.content
            delta = getattr(choice, "delta", None)
            text = getattr(delta, "content", None) if delta else None

            # Fallbacks for other events (role/tool/etc.)—don’t print non-content
            if text:
                print(text, end="", flush=True)
        print("\n--- streaming end ---\n")
        return None
    else:
        return resp.choices[0].message.content
    
if __name__ == "__main__":
    prompt = "Explain the theory of relativity in simple terms."
    print("Standard completion:")
    print(chat("Summarize the main trends in global cloud computing for 2024.", stream=False))

    # print("\nStreaming completion:")
    # chat("Summarize the main trends in global cloud computing for 2024.", stream=True)
