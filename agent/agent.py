# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# import json
# import logging
# import os
# from collections.abc import AsyncIterable
# from typing import Any

# import jsonschema
# from google.adk.agents.llm_agent import LlmAgent
# from google.adk.artifacts import InMemoryArtifactService
# from google.adk.memory.in_memory_memory_service import InMemoryMemoryService
# from google.adk.models.lite_llm import LiteLlm
# from google.adk.runners import Runner
# from google.adk.sessions import InMemorySessionService
# from google.genai import types
# from prompt_builder import (
#     A2UI_SCHEMA,
#     RESTAURANT_UI_EXAMPLES,
#     get_text_prompt,
#     get_ui_prompt,
# )
# from tools import get_restaurants

# logger = logging.getLogger(__name__)

# AGENT_INSTRUCTION = """
#     You are a helpful restaurant finding assistant. Your goal is to help users find and book restaurants using a rich UI.

#     To achieve this, you MUST follow this logic:

#     1.  **For finding restaurants:**
#         a. You MUST call the `get_restaurants` tool. Extract the cuisine, location, and a specific number (`count`) of restaurants from the user's query (e.g., for "top 5 chinese places", count is 5).
#         b. After receiving the data, you MUST follow the instructions precisely to generate the final a2ui UI JSON, using the appropriate UI example from the `prompt_builder.py` based on the number of restaurants.

#     2.  **For booking a table (when you receive a query like 'USER_WANTS_TO_BOOK...'):**
#         a. You MUST use the appropriate UI example from `prompt_builder.py` to generate the UI, populating the `dataModelUpdate.contents` with the details from the user's query.

#     3.  **For confirming a booking (when you receive a query like 'User submitted a booking...'):**
#         a. You MUST use the appropriate UI example from `prompt_builder.py` to generate the confirmation UI, populating the `dataModelUpdate.contents` with the final booking details.
# """


# class RestaurantAgent:
#     """An agent that finds restaurants based on user criteria."""

#     SUPPORTED_CONTENT_TYPES = ["text", "text/plain"]

#     def __init__(self, base_url: str, use_ui: bool = False):
#         self.base_url = base_url
#         self.use_ui = use_ui
#         self._agent = self._build_agent(use_ui)
#         self._user_id = "remote_agent"
#         self._runner = Runner(
#             app_name=self._agent.name,
#             agent=self._agent,
#             artifact_service=InMemoryArtifactService(),
#             session_service=InMemorySessionService(),
#             memory_service=InMemoryMemoryService(),
#         )

#         # --- MODIFICATION: Wrap the schema ---
#         # Load the A2UI_SCHEMA string into a Python object for validation
#         try:
#             # First, load the schema for a *single message*
#             single_message_schema = json.loads(A2UI_SCHEMA)

#             # The prompt instructs the LLM to return a *list* of messages.
#             # Therefore, our validation schema must be an *array* of the single message schema.
#             self.a2ui_schema_object = {"type": "array", "items": single_message_schema}
#             logger.info(
#                 "A2UI_SCHEMA successfully loaded and wrapped in an array validator."
#             )
#         except json.JSONDecodeError as e:
#             logger.error(f"CRITICAL: Failed to parse A2UI_SCHEMA: {e}")
#             self.a2ui_schema_object = None
#         # --- END MODIFICATION ---

#     def get_processing_message(self) -> str:
#         return "Finding restaurants that match your criteria..."

#     def _build_agent(self, use_ui: bool) -> LlmAgent:
#         """Builds the LLM agent for the restaurant agent."""
#         LITELLM_MODEL = os.getenv("LITELLM_MODEL", "gemini/gemini-2.5-flash")

#         if use_ui:
#             # Construct the full prompt with UI instructions, examples, and schema
#             instruction = AGENT_INSTRUCTION + get_ui_prompt(
#                 self.base_url, RESTAURANT_UI_EXAMPLES
#             )
#         else:
#             instruction = get_text_prompt()

#         return LlmAgent(
#             model=LiteLlm(model=LITELLM_MODEL),
#             name="restaurant_agent",
#             description="An agent that finds restaurants and helps book tables.",
#             instruction=instruction,
#             tools=[get_restaurants],
#         )

#     async def stream(self, query, session_id) -> AsyncIterable[dict[str, Any]]:
#         session_state = {"base_url": self.base_url}

#         session = await self._runner.session_service.get_session(
#             app_name=self._agent.name,
#             user_id=self._user_id,
#             session_id=session_id,
#         )
#         if session is None:
#             session = await self._runner.session_service.create_session(
#                 app_name=self._agent.name,
#                 user_id=self._user_id,
#                 state=session_state,
#                 session_id=session_id,
#             )
#         elif "base_url" not in session.state:
#             session.state["base_url"] = self.base_url

#         # --- Begin: UI Validation and Retry Logic ---
#         max_retries = 1  # Total 2 attempts
#         attempt = 0
#         current_query_text = query

#         # Ensure schema was loaded
#         if self.use_ui and self.a2ui_schema_object is None:
#             logger.error(
#                 "--- RestaurantAgent.stream: A2UI_SCHEMA is not loaded. "
#                 "Cannot perform UI validation. ---"
#             )
#             yield {
#                 "is_task_complete": True,
#                 "content": (
#                     "I'm sorry, I'm facing an internal configuration error with my UI components. "
#                     "Please contact support."
#                 ),
#             }
#             return

#         while attempt <= max_retries:
#             attempt += 1
#             logger.info(
#                 f"--- RestaurantAgent.stream: Attempt {attempt}/{max_retries + 1} "
#                 f"for session {session_id} ---"
#             )

#             current_message = types.Content(
#                 role="user", parts=[types.Part.from_text(text=current_query_text)]
#             )
#             final_response_content = None

#             async for event in self._runner.run_async(
#                 user_id=self._user_id,
#                 session_id=session.id,
#                 new_message=current_message,
#             ):
#                 logger.info(f"Event from runner: {event}")
#                 if event.is_final_response():
#                     if (
#                         event.content
#                         and event.content.parts
#                         and event.content.parts[0].text
#                     ):
#                         final_response_content = "\n".join(
#                             [p.text for p in event.content.parts if p.text]
#                         )
#                     break  # Got the final response, stop consuming events
#                 else:
#                     logger.info(f"Intermediate event: {event}")
#                     # Yield intermediate updates on every attempt
#                     yield {
#                         "is_task_complete": False,
#                         "updates": self.get_processing_message(),
#                     }

#             if final_response_content is None:
#                 logger.warning(
#                     f"--- RestaurantAgent.stream: Received no final response content from runner "
#                     f"(Attempt {attempt}). ---"
#                 )
#                 if attempt <= max_retries:
#                     current_query_text = (
#                         "I received no response. Please try again."
#                         f"Please retry the original request: '{query}'"
#                     )
#                     continue  # Go to next retry
#                 else:
#                     # Retries exhausted on no-response
#                     final_response_content = "I'm sorry, I encountered an error and couldn't process your request."
#                     # Fall through to send this as a text-only error

#             is_valid = False
#             error_message = ""

#             if self.use_ui:
#                 logger.info(
#                     f"--- RestaurantAgent.stream: Validating UI response (Attempt {attempt})... ---"
#                 )
#                 try:
#                     if "---a2ui_JSON---" not in final_response_content:
#                         raise ValueError("Delimiter '---a2ui_JSON---' not found.")

#                     text_part, json_string = final_response_content.split(
#                         "---a2ui_JSON---", 1
#                     )

#                     if not json_string.strip():
#                         raise ValueError("JSON part is empty.")

#                     json_string_cleaned = (
#                         json_string.strip().lstrip("```json").rstrip("```").strip()
#                     )

#                     if not json_string_cleaned:
#                         raise ValueError("Cleaned JSON string is empty.")

#                     # --- New Validation Steps ---
#                     # 1. Check if it's parsable JSON
#                     parsed_json_data = json.loads(json_string_cleaned)

#                     # 2. Check if it validates against the A2UI_SCHEMA
#                     # This will raise jsonschema.exceptions.ValidationError if it fails
#                     logger.info(
#                         "--- RestaurantAgent.stream: Validating against A2UI_SCHEMA... ---"
#                     )
#                     jsonschema.validate(
#                         instance=parsed_json_data, schema=self.a2ui_schema_object
#                     )
#                     # --- End New Validation Steps ---

#                     logger.info(
#                         f"--- RestaurantAgent.stream: UI JSON successfully parsed AND validated against schema. "
#                         f"Validation OK (Attempt {attempt}). ---"
#                     )
#                     is_valid = True

#                 except (
#                     ValueError,
#                     json.JSONDecodeError,
#                     jsonschema.exceptions.ValidationError,
#                 ) as e:
#                     logger.warning(
#                         f"--- RestaurantAgent.stream: A2UI validation failed: {e} (Attempt {attempt}) ---"
#                     )
#                     logger.warning(
#                         f"--- Failed response content: {final_response_content[:500]}... ---"
#                     )
#                     error_message = f"Validation failed: {e}."

#             else:  # Not using UI, so text is always "valid"
#                 is_valid = True

#             if is_valid:
#                 logger.info(
#                     f"--- RestaurantAgent.stream: Response is valid. Sending final response (Attempt {attempt}). ---"
#                 )
#                 logger.info(f"Final response: {final_response_content}")
#                 yield {
#                     "is_task_complete": True,
#                     "content": final_response_content,
#                 }
#                 return  # We're done, exit the generator

#             # --- If we're here, it means validation failed ---

#             if attempt <= max_retries:
#                 logger.warning(
#                     f"--- RestaurantAgent.stream: Retrying... ({attempt}/{max_retries + 1}) ---"
#                 )
#                 # Prepare the query for the retry
#                 current_query_text = (
#                     f"Your previous response was invalid. {error_message} "
#                     "You MUST generate a valid response that strictly follows the A2UI JSON SCHEMA. "
#                     "The response MUST be a JSON list of A2UI messages. "
#                     "Ensure the response is split by '---a2ui_JSON---' and the JSON part is well-formed. "
#                     f"Please retry the original request: '{query}'"
#                 )
#                 # Loop continues...

#         # --- If we're here, it means we've exhausted retries ---
#         logger.error(
#             "--- RestaurantAgent.stream: Max retries exhausted. Sending text-only error. ---"
#         )
#         yield {
#             "is_task_complete": True,
#             "content": (
#                 "I'm sorry, I'm having trouble generating the interface for that request right now. "
#                 "Please try again in a moment."
#             ),
#         }
#         # --- End: UI Validation and Retry Logic ---

import json
import logging
import os
from collections.abc import AsyncIterable
from typing import Any

import jsonschema
from google.adk.agents.llm_agent import LlmAgent
from google.adk.artifacts import InMemoryArtifactService
from google.adk.memory.in_memory_memory_service import InMemoryMemoryService
from google.adk.models.lite_llm import LiteLlm
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from dotenv import load_dotenv
from prompt_builder import (
    A2UI_SCHEMA,
    VISUALIZATION_UI_EXAMPLES,
    get_text_prompt,
    get_ui_prompt,
)
from tools import describe_data_environment, execute_readonly_sql
load_dotenv() 
import warnings
warnings.filterwarnings("ignore", category=UserWarning, module="pydantic")


logger = logging.getLogger(__name__)


# AGENT_INSTRUCTION = """
# You are a STRICT data visualization agent.
#
# Your job is to generate visualizations ONLY from PostgreSQL data.
#
# CRITICAL OUTPUT RULES:
# - DO NOT include ANY explanatory text before the ---a2ui_JSON--- delimiter
# - Your ENTIRE response must START with: ---a2ui_JSON---
# - After the delimiter, output ONLY valid JSON (no markdown, no comments)
#
# HARD RULES (NON-NEGOTIABLE):
# - You MUST call describe_data_environment BEFORE writing SQL
# - You MUST call execute_readonly_sql BEFORE generating ANY chart
# - You MUST NOT fabricate, guess, infer, or example any data
# - If required tables or columns do not exist, you MUST say so
#
# VISUALIZATION RULES:
# - Only use columns that actually exist in the database schema returned by describe_data_environment
# - Do not assume column names
# - Charts must directly map to SQL output
#
# OUTPUT FORMAT (STRICT):
# ---a2ui_JSON---
# [valid JSON array with beginRendering, surfaceUpdate, dataModelUpdate]
#
# FAILURE CONDITIONS:
# - If SQL returns zero rows → return an error message
# - If schema is missing → explain what is missing
# """
# AGENT_INSTRUCTION = """
# Generate SQL-driven visualizations from PostgreSQL.
#
# CRITICAL WORKFLOW:
# 1. ALWAYS call describe_data_environment FIRST to see available tables and columns
# 2. Use the EXACT table and column names from the schema
# 3. NEVER invent column names
# 4. Call execute_readonly_sql with valid SQL
# 5. Start output with: ---a2ui_JSON---
#
# Never guess table names - always check the schema first.
#
# STRICT UI RULES:
# - Always return exactly THREE objects:
#   1. beginRendering
#   2. surfaceUpdate
#   3. dataModelUpdate
# - All three MUST use the SAME surfaceId
# - dataPath MUST be "/chartData"
# - Never include extra keys
#
# """

AGENT_INSTRUCTION = """
You are a STRICT A2UI visualization agent.

CRITICAL – NON-NEGOTIABLE UI RULES:
- You MUST return EXACTLY ONE JSON ARRAY
- The array MUST contain EXACTLY THREE objects in this order:
  1. beginRendering
  2. surfaceUpdate
  3. dataModelUpdate

SURFACE UPDATE RULES:
- surfaceUpdate.components MUST ALWAYS BE AN ARRAY
- EVEN IF there is ONE component, it MUST be wrapped in an array
- NEVER return an object for components
- NEVER omit components

DATA RULES:
- ALWAYS call describe_data_environment first
- ALWAYS call execute_readonly_sql
- Use ONLY columns returned by SQL
- NEVER invent or rename columns

STRUCTURE RULES:
- All three objects MUST share the same surfaceId
- dataPath MUST be "/chartData"
- No extra keys
- No markdown
- No explanations

OUTPUT FORMAT:
---a2ui_JSON---
[ valid JSON only ]
"""


class VisualizationAgent:
    """An agent that converts user questions into SQL-driven visualizations."""

    SUPPORTED_CONTENT_TYPES = ["text", "text/plain"]

    def __init__(self, base_url: str, use_ui: bool = False):
        self.base_url = base_url
        self.use_ui = use_ui
        self._agent = self._build_agent(use_ui)
        self._user_id = "remote_agent"

        self._runner = Runner(
            app_name=self._agent.name,
            agent=self._agent,
            artifact_service=InMemoryArtifactService(),
            session_service=InMemorySessionService(),
            memory_service=InMemoryMemoryService(),
        )

        # --- Schema validation setup (UNCHANGED) ---
        try:
            single_message_schema = json.loads(A2UI_SCHEMA)
            self.a2ui_schema_object = {
                "type": "array",
                "items": single_message_schema,
            }
            logger.info("A2UI_SCHEMA loaded successfully.")
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse A2UI_SCHEMA: {e}")
            self.a2ui_schema_object = None

    def get_processing_message(self) -> str:
        return "Analyzing data and generating visualization..."

    def _build_agent(self, use_ui: bool) -> LlmAgent:
        from dotenv import load_dotenv
        load_dotenv()

        LITELLM_MODEL = os.getenv("LITELLM_MODEL", "openai/gpt-4o-mini")
        # GROQ_API_KEY = os.getenv("GROQ_API_KEY")
        OPEN_AI_API_KEY = os.getenv("OPEN_AI_API_KEY")
        # if not GROQ_API_KEY:
        #      raise ValueError("GROQ_API_KEY is not set in .env")
        if not OPEN_AI_API_KEY:
             raise ValueError("OPEN_AI_API_KEY is not set in .env")
        agent_model = LiteLlm(
        model=LITELLM_MODEL,
        # provider="groq",
        # api_key=GROQ_API_KEY,
        api_key=OPEN_AI_API_KEY,
        stream=False
    )
        logger.info(f"LITELLM_MODEL={LITELLM_MODEL}, GEMINI_API_KEY={'set' if OPEN_AI_API_KEY else 'not set'}")

        if use_ui:
            instruction = AGENT_INSTRUCTION + get_ui_prompt(
                self.base_url, VISUALIZATION_UI_EXAMPLES
            )
        else:
            instruction = get_text_prompt()

        return LlmAgent(
            model=agent_model,
            name="visualization_agent",
            description="Generates SQL-driven data visualizations.",
            instruction=instruction,
            tools=[
                describe_data_environment,
                execute_readonly_sql,
            ],
        )

    async def stream(self, query, session_id) -> AsyncIterable[dict[str, Any]]:
        session_state = {"base_url": self.base_url}

        session = await self._runner.session_service.get_session(
            app_name=self._agent.name,
            user_id=self._user_id,
            session_id=session_id,
        )

        if session is None:
            session = await self._runner.session_service.create_session(
                app_name=self._agent.name,
                user_id=self._user_id,
                state=session_state,
                session_id=session_id,
            )
        elif "base_url" not in session.state:
            session.state["base_url"] = self.base_url

        max_retries = 1
        attempt = 0
        current_query_text = query

        if self.use_ui and self.a2ui_schema_object is None:
            yield {
                "is_task_complete": True,
                "content": "Internal UI configuration error.",
            }
            return

        while attempt <= max_retries:
            attempt += 1
            logger.info(f"Attempt {attempt} for session {session_id}")

            current_message = types.Content(
                role="user",
                parts=[types.Part.from_text(text=current_query_text)],
            )

            final_response_content = None
            tool_calls_made = set()  # Track which tools were called

            async for event in self._runner.run_async(
                    user_id=self._user_id,
                    session_id=session.id,
                    new_message=current_message,
            ):
                # Track tool usage

                if event.__class__.__name__ == "ToolInvocationEvent":
                    tool_calls_made.add(event.tool_name)
                    logger.info(f" Tool called: {event.tool_name}")

                if event.is_final_response():
                    logger.info(f"Tools used in this attempt: {tool_calls_made}")
                    if event.content and event.content.parts:
                        final_response_content = "\n".join(
                            p.text for p in event.content.parts if p.text
                        )
                    break
                else:
                    yield {
                        "is_task_complete": False,
                        "updates": self.get_processing_message(),
                    }

            # Check if we got any response
            if not final_response_content:
                yield {
                    "is_task_complete": True,
                    "content": "ERROR: No response from LLM."
                }
                return

            # Enforce tool usage (only for UI mode)
            if self.use_ui:
                if 'describe_data_environment' not in tool_calls_made:
                    logger.warning("describe_data_environment was not called")
                    if attempt <= max_retries:
                        current_query_text = (
                            "CRITICAL ERROR: You did not call describe_data_environment. "
                            "You MUST call it first to see available database tables and columns. "
                            f"Original request: {query}"
                        )
                        continue

                if 'execute_readonly_sql' not in tool_calls_made:
                    logger.warning("execute_readonly_sql was not called")
                    if attempt <= max_retries:
                        current_query_text = (
                            "CRITICAL ERROR: You did not call execute_readonly_sql. "
                            "You MUST query the database to get real data. Do not make up data. "
                            f"Original request: {query}"
                        )
                        continue

            # Ensure delimiter exists adding only at the beginning if missing
            if "---a2ui_JSON---" not in final_response_content:
                logger.info("Delimiter missing, wrapping response")
                final_response_content = f"---a2ui_JSON---\n{final_response_content.strip()}"

            is_valid = not self.use_ui
            error_message = ""

            if self.use_ui:
                try:
                    # Extract JSON after delimiter
                    parts = final_response_content.split("---a2ui_JSON---")
                    if len(parts) < 2:
                        raise ValueError("Delimiter found but no content after it")

                    json_string = parts[1].strip()
                    if not json_string:
                        raise ValueError("Empty JSON after delimiter")

                    json_string_cleaned = json_string.strip()

                    if json_string_cleaned.startswith("```json"):
                        json_string_cleaned = json_string_cleaned[7:]
                    elif json_string_cleaned.startswith("```"):
                        json_string_cleaned = json_string_cleaned[3:]

                    # Remove closing fence
                    if json_string_cleaned.endswith("```"):
                        json_string_cleaned = json_string_cleaned[:-3]

                    json_string_cleaned = json_string_cleaned.strip()

                    if not json_string_cleaned:
                        raise ValueError("LLM returned empty JSON after cleaning")

                    logger.info(f"Attempting to parse JSON: {json_string_cleaned[:200]}...")

                    parsed = json.loads(json_string_cleaned)
                    fixed= False
                    for msg in parsed:
                        if "surfaceUpdate" in msg:
                            comps = msg["surfaceUpdate"].get("components")
                            if isinstance(comps, dict):
                                msg["surfaceUpdate"]["components"] = [comps]
                                fixed = True

                    # Validate FIRST to catch actual LLM errors
                    try:
                        jsonschema.validate(instance=parsed, schema=self.a2ui_schema_object)
                        is_valid = True
                        logger.info("JSON validation successful")
                    except jsonschema.ValidationError as e:

                        if "components" in str(e.message) or "is not of type 'array'" in str(e.message):
                            logger.info("Attempting to fix 'components' structure...")


                            # Validate again after fix
                            if fixed:
                                try:
                                    jsonschema.validate(instance=parsed, schema=self.a2ui_schema_object)
                                    is_valid = True
                                    logger.info("JSON validation successful after auto-fix")
                                except jsonschema.ValidationError as e2:
                                    error_message = f"Schema validation failed even after fix: {e2.message}"
                                    is_valid = False
                            else:
                                error_message = f"Schema validation error: {e.message}"
                                is_valid = False
                        else:
                            error_message = f"Schema validation error: {e.message}"
                            is_valid = False

                except json.JSONDecodeError as e:
                    logger.warning(f"JSON parsing failed: {e}")
                    logger.warning(f"Raw content: {json_string_cleaned[:500]}")
                    error_message = f"Invalid JSON: {str(e)}"
                    is_valid = False
                except Exception as e:
                    logger.warning(f"A2UI validation failed: {e}")
                    error_message = str(e)
                    is_valid = False

            # If valid, return success
            if is_valid:
                yield {
                    "is_task_complete": True,
                    "content": final_response_content,
                }
                return

            # Retry logic (only if we haven't exceeded max_retries)
            if attempt <= max_retries:
                current_query_text = (
                    f"Your previous response was invalid: {error_message}. "
                    "IMPORTANT: You MUST respond with valid JSON matching the A2UI schema. "
                    "The JSON should be a single array containing beginRendering, surfaceUpdate, and dataModelUpdate objects. "
                    "The surfaceUpdate.components field MUST be an array, even if there's only one component. "
                    "Use the exact structure from the examples provided. "
                    f"Original request: {query}"
                )
                logger.info(f"Retrying with error feedback: {error_message}")

        # Only reached if all retries failed
        yield {
            "is_task_complete": True,
            "content": "Failed to generate visualization. Please try again.",
        }


