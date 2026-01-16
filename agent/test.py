import asyncio
import sys
import json
from decimal import Decimal
from agent import VisualizationAgent
import warnings

# Ignore Pydantic serialization warnings
warnings.filterwarnings("ignore", category=UserWarning, module="pydantic")

agent = VisualizationAgent(
    base_url="http://localhost:8000",
    use_ui=True
)
def convert_decimals(obj):
    if isinstance(obj, list):
        return [convert_decimals(i) for i in obj]
    elif isinstance(obj, dict):
        return {k: convert_decimals(v) for k, v in obj.items()}
    elif isinstance(obj, Decimal):
        return float(obj)
    else:
        return obj

async def test(query: str):
    print(f"\nTesting query: {query}\n")

    try:
        async for resp in agent.stream(query, "test-session"):
            # Show progress updates
            if not resp.get("is_task_complete"):
                print(f"{resp.get('updates', 'Processing...')}")
                continue

            # Check if we got an error
            if "content" in resp:
                content = resp["content"]

                # Check for error messages
                if content.startswith("ERROR:") or content.startswith("Failed"):
                    print(f"Error: {content}")
                    return

                # Extract A2UI JSON
                if "---a2ui_JSON---" in content:
                    parts = content.split("---a2ui_JSON---")
                    if len(parts) >= 2:
                        a2ui_json = parts[1].strip()

                        # Remove markdown fences
                        a2ui_json = a2ui_json.lstrip("```json").rstrip("```").strip()

                        if not a2ui_json:
                            print("LLM returned empty JSON")
                            return

                        try:
                            parsed = json.loads(a2ui_json)
                            parsed = convert_decimals(parsed)
                            print("Valid A2UI JSON generated:\n")
                            print(json.dumps(parsed, indent=2))
                            return
                        except json.JSONDecodeError as e:
                            print(f"Invalid JSON: {e}")
                            print(f"Raw content: {a2ui_json[:500]}")
                            return
                else:
                    print(f"No A2UI delimiter found in response:\n{content[:500]}")
                    return

    except Exception as e:
        print(f"Exception during test: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('Usage: python agent/test.py "Show total sales by category"')
        sys.exit(1)

    asyncio.run(test(sys.argv[1]))