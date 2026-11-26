# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "5"
# ///
# DBTITLE 1,Welcome to Your Agentic Loop Workbook!
# MAGIC %md
# MAGIC # 🚀 Build Your Own Agentic Loop - Practice Workbook
# MAGIC
# MAGIC Welcome! You're about to build a working AI agent from scratch, one tiny step at a time.
# MAGIC
# MAGIC ## What You'll Build:
# MAGIC * A tool definition (what your agent can do)
# MAGIC * A mock Claude response (simulating the AI)
# MAGIC * An agentic loop (the brain of your agent)
# MAGIC * Tool execution (making things happen)
# MAGIC * Your own custom tool (your creation!)
# MAGIC
# MAGIC ## How This Works:
# MAGIC 1. Each exercise has an **empty cell** for you to code
# MAGIC 2. **Hints** are provided if you get stuck (progressive difficulty)
# MAGIC 3. **Solutions** are at the end of each section
# MAGIC 4. Build at your own pace - there's no rush!
# MAGIC
# MAGIC ## Rules:
# MAGIC * Try the exercise first before looking at hints
# MAGIC * Type the code yourself (no copy-paste for learning!)
# MAGIC * It's okay to make mistakes - that's how you learn
# MAGIC * Run your code to test it
# MAGIC
# MAGIC **Ready? Let's start with something simple! 👇**

# COMMAND ----------

# DBTITLE 1,PART 1: Warm-Up - Define a Simple Tool
# MAGIC %md
# MAGIC # PART 1: WARM-UP 🏋️
# MAGIC
# MAGIC ## Exercise 1: Define Your First Tool
# MAGIC
# MAGIC **Goal:** Create a tool definition for an `add_numbers` tool that adds two numbers together.
# MAGIC
# MAGIC **What you need:**
# MAGIC A tool is just a Python dictionary with:
# MAGIC * `name` - what the tool is called
# MAGIC * `description` - what it does (in plain English)
# MAGIC * `input_schema` - defines the parameters it needs
# MAGIC
# MAGIC **Your Task:**
# MAGIC Create a tool dictionary that:
# MAGIC * Is named `"add_numbers"`
# MAGIC * Has a description explaining it adds two numbers
# MAGIC * Has an `input_schema` with two number parameters: `a` and `b`
# MAGIC * Both parameters are required
# MAGIC
# MAGIC **Tip:** The `input_schema` follows JSON Schema format:
# MAGIC ```python
# MAGIC {
# MAGIC     "type": "object",
# MAGIC     "properties": {
# MAGIC         "parameter_name": {"type": "number", "description": "..."}
# MAGIC     },
# MAGIC     "required": ["parameter_name"]
# MAGIC }
# MAGIC ```
# MAGIC
# MAGIC Try it in the cell below! 👇

# COMMAND ----------

# DBTITLE 1,YOUR CODE: Exercise 1
# Exercise 1: Define the add_numbers tool
# Create a dictionary with name, description, and input_schema

add_numbers_tool = {
    # Your code here!
}

# Test your tool definition
print("Tool name:", add_numbers_tool.get("name"))
print("Tool description:", add_numbers_tool.get("description"))
print("Required parameters:", add_numbers_tool.get("input_schema", {}).get("required"))

# COMMAND ----------

# DBTITLE 1,💡 Hint 1 - Structure
# MAGIC %md
# MAGIC ## 💡 Hint 1: Overall Structure
# MAGIC
# MAGIC Your tool dictionary should look like this:
# MAGIC
# MAGIC ```python
# MAGIC add_numbers_tool = {
# MAGIC     "name": "___",
# MAGIC     "description": "___",
# MAGIC     "input_schema": {
# MAGIC         "type": "object",
# MAGIC         "properties": {
# MAGIC             # Define a and b here
# MAGIC         },
# MAGIC         "required": ["___", "___"]
# MAGIC     }
# MAGIC }
# MAGIC ```
# MAGIC
# MAGIC Fill in the blanks!

# COMMAND ----------

# DBTITLE 1,💡 Hint 2 - Properties
# MAGIC %md
# MAGIC ## 💡 Hint 2: Defining Properties
# MAGIC
# MAGIC Each property in `properties` should be structured like:
# MAGIC
# MAGIC ```python
# MAGIC "a": {
# MAGIC     "type": "number",
# MAGIC     "description": "The first number to add"
# MAGIC }
# MAGIC ```
# MAGIC
# MAGIC You need two properties: `a` and `b`, both with `type: "number"`

# COMMAND ----------

# DBTITLE 1,✋ Try Exercise 1 First!
# MAGIC %md
# MAGIC ---
# MAGIC ## ✋ Stop! Try the exercise yourself first!
# MAGIC
# MAGIC **Don't scroll down yet!** The solution is at the **very end of the notebook** in the Solutions section.
# MAGIC
# MAGIC Spend 5-10 minutes trying to figure it out. Use the hints above if you get stuck!
# MAGIC
# MAGIC ---

# COMMAND ----------

# DBTITLE 1,✋ Try Exercise 2 First!
# MAGIC %md
# MAGIC ---
# MAGIC ## ✋ Stop! Try the exercise yourself first!
# MAGIC
# MAGIC **Don't scroll down yet!** The solution is at the **very end of the notebook** in the Solutions section.
# MAGIC
# MAGIC Spend 5-10 minutes trying to figure it out. Use the hints above if you get stuck!
# MAGIC
# MAGIC ---

# COMMAND ----------

# DBTITLE 1,✋ Try Exercise 3 First!
# MAGIC %md
# MAGIC ---
# MAGIC ## ✋ Stop! Try the exercise yourself first!
# MAGIC
# MAGIC **Don't scroll down yet!** The solution is at the **very end of the notebook** in the Solutions section.
# MAGIC
# MAGIC This is THE most important pattern in agentic systems! Try it yourself!
# MAGIC
# MAGIC ---

# COMMAND ----------

# DBTITLE 1,PART 2: Build a Mock Response
# MAGIC %md
# MAGIC # PART 2: MOCK RESPONSE 🤖
# MAGIC
# MAGIC ## Exercise 2: Create a MockResponse Class
# MAGIC
# MAGIC **Goal:** Build a simple class that simulates what Claude's API returns.
# MAGIC
# MAGIC **Background:**
# MAGIC When you call Claude's API, you get back a response object with:
# MAGIC * `content` - a list of content blocks (text and/or tool_use)
# MAGIC * `stop_reason` - why the model stopped ("tool_use" or "end_turn")
# MAGIC * `id` - a unique message ID
# MAGIC
# MAGIC **Your Task:**
# MAGIC Create a Python class called `MockResponse` that:
# MAGIC * Takes `content` and `stop_reason` as constructor parameters
# MAGIC * Stores them as instance variables
# MAGIC * Generates a fake `id` like `"msg_12345"`
# MAGIC
# MAGIC **Example usage:**
# MAGIC ```python
# MAGIC response = MockResponse(
# MAGIC     content=[{"type": "text", "text": "Hello!"}],
# MAGIC     stop_reason="end_turn"
# MAGIC )
# MAGIC print(response.stop_reason)  # Should print: end_turn
# MAGIC ```
# MAGIC
# MAGIC Ready? Try it below! 👇

# COMMAND ----------

# DBTITLE 1,YOUR CODE: Exercise 2
# Exercise 2: Create the MockResponse class

class MockResponse:
    # Your code here!
    pass

# Test your class
test_response = MockResponse(
    content=[{"type": "text", "text": "Hello!"}],
    stop_reason="end_turn"
)

print("Response ID:", test_response.id)
print("Stop reason:", test_response.stop_reason)
print("Content:", test_response.content)

# COMMAND ----------

# DBTITLE 1,💡 Hint 1 - Constructor
# MAGIC %md
# MAGIC ## 💡 Hint 1: The Constructor
# MAGIC
# MAGIC You need an `__init__` method that takes parameters and stores them:
# MAGIC
# MAGIC ```python
# MAGIC class MockResponse:
# MAGIC     def __init__(self, content, stop_reason):
# MAGIC         # Store the parameters as instance variables
# MAGIC         # Also create an id
# MAGIC ```
# MAGIC
# MAGIC Remember: instance variables use `self.variable_name`

# COMMAND ----------

# DBTITLE 1,💡 Hint 2 - Complete Structure
# MAGIC %md
# MAGIC ## 💡 Hint 2: Complete Structure
# MAGIC
# MAGIC ```python
# MAGIC class MockResponse:
# MAGIC     def __init__(self, content, stop_reason):
# MAGIC         self.content = ___
# MAGIC         self.stop_reason = ___
# MAGIC         self.id = "msg_12345"  # A fake ID
# MAGIC ```
# MAGIC
# MAGIC Fill in the blanks with the parameter names!

# COMMAND ----------

# DBTITLE 1,PART 3: The Agentic Loop
# MAGIC %md
# MAGIC # PART 3: THE AGENTIC LOOP 🔁
# MAGIC
# MAGIC ## Exercise 3: Write a Basic Agentic Loop
# MAGIC
# MAGIC **Goal:** Create a loop that checks `stop_reason` to decide what to do next.
# MAGIC
# MAGIC **The Pattern:**
# MAGIC ```
# MAGIC 1. Get a response from the model
# MAGIC 2. Check stop_reason:
# MAGIC    - If "tool_use" → execute tools and loop again
# MAGIC    - If "end_turn" → return the final answer
# MAGIC ```
# MAGIC
# MAGIC **Your Task:**
# MAGIC Write a function called `simple_agent_loop()` that:
# MAGIC * Creates a mock response with `stop_reason="end_turn"`
# MAGIC * Checks the `stop_reason`
# MAGIC * If it's `"end_turn"`, returns the text from `content[0]["text"]`
# MAGIC * Prints what it's doing
# MAGIC
# MAGIC **Starter response:**
# MAGIC ```python
# MAGIC response = MockResponse(
# MAGIC     content=[{"type": "text", "text": "The answer is 42"}],
# MAGIC     stop_reason="end_turn"
# MAGIC )
# MAGIC ```
# MAGIC
# MAGIC **Key Learning:** This is THE most important pattern in agentic systems! 🎯

# COMMAND ----------

# DBTITLE 1,YOUR CODE: Exercise 3
# Exercise 3: Write a simple agentic loop

def simple_agent_loop():
    # 1. Create a mock response
    
    # 2. Check the stop_reason
    
    # 3. Return the final answer
    
    pass

# Test your loop
result = simple_agent_loop()
print("Final result:", result)

# COMMAND ----------

# DBTITLE 1,💡 Hint 1 - The Pattern
# MAGIC %md
# MAGIC ## 💡 Hint 1: The Check Pattern
# MAGIC
# MAGIC The key pattern is:
# MAGIC
# MAGIC ```python
# MAGIC if response.stop_reason == "end_turn":
# MAGIC     # Extract and return the text
# MAGIC     return ...
# MAGIC ```
# MAGIC
# MAGIC You need to:
# MAGIC 1. Create the MockResponse
# MAGIC 2. Use an if statement to check stop_reason
# MAGIC 3. Return `response.content[0]["text"]`

# COMMAND ----------

# DBTITLE 1,💡 Hint 2 - Full Structure
# MAGIC %md
# MAGIC ## 💡 Hint 2: Full Structure
# MAGIC
# MAGIC ```python
# MAGIC def simple_agent_loop():
# MAGIC     # Create mock response
# MAGIC     response = MockResponse(
# MAGIC         content=[{"type": "text", "text": "The answer is 42"}],
# MAGIC         stop_reason="end_turn"
# MAGIC     )
# MAGIC     
# MAGIC     print(f"Stop reason: {response.stop_reason}")
# MAGIC     
# MAGIC     # Check stop_reason
# MAGIC     if response.stop_reason == "end_turn":
# MAGIC         return response.content[0]["text"]
# MAGIC ```
# MAGIC
# MAGIC Almost there!

# COMMAND ----------

# DBTITLE 1,PART 4: Add Tool Execution
# MAGIC %md
# MAGIC # PART 4: TOOL EXECUTION 🔧
# MAGIC
# MAGIC ## Exercise 4: Execute Tools in Your Loop
# MAGIC
# MAGIC **Goal:** Handle `stop_reason="tool_use"` by executing the tool and continuing.
# MAGIC
# MAGIC **The Flow:**
# MAGIC ```
# MAGIC Response has stop_reason="tool_use"
# MAGIC → Extract tool name and inputs from content
# MAGIC → Execute the tool function
# MAGIC → Get result
# MAGIC → (In real agent: send result back to model)
# MAGIC ```
# MAGIC
# MAGIC **Your Task:**
# MAGIC Write a function `agent_with_tool_execution()` that:
# MAGIC * Creates a response with `stop_reason="tool_use"`
# MAGIC * The content should have a tool_use block:
# MAGIC   ```python
# MAGIC   {"type": "tool_use", "name": "add_numbers", "input": {"a": 5, "b": 3}}
# MAGIC   ```
# MAGIC * Checks if `stop_reason == "tool_use"`
# MAGIC * Extracts the tool name and input
# MAGIC * Calls `add_numbers(a, b)` and prints the result
# MAGIC
# MAGIC **Helper function provided:**
# MAGIC ```python
# MAGIC def add_numbers(a, b):
# MAGIC     return a + b
# MAGIC ```
# MAGIC
# MAGIC Time to make your agent DO something! 💪

# COMMAND ----------

# DBTITLE 1,Setup: Tool Function
# Setup: The actual tool function

def add_numbers(a, b):
    """Adds two numbers together"""
    return a + b

print("✓ Tool function ready!")
print("Test:", add_numbers(5, 3))

# COMMAND ----------

# DBTITLE 1,YOUR CODE: Exercise 4
# Exercise 4: Agent with tool execution

def agent_with_tool_execution():
    # 1. Create a response with tool_use
    
    # 2. Check if stop_reason is "tool_use"
    
    # 3. Extract tool name and input
    
    # 4. Execute the tool
    
    # 5. Print and return the result
    
    pass

# Test your agent
result = agent_with_tool_execution()
print("Agent returned:", result)

# COMMAND ----------

# DBTITLE 1,💡 Hint 1 - Response Structure
# MAGIC %md
# MAGIC ## 💡 Hint 1: Tool Use Response
# MAGIC
# MAGIC Your response should look like:
# MAGIC
# MAGIC ```python
# MAGIC response = MockResponse(
# MAGIC     content=[
# MAGIC         {"type": "tool_use", "name": "add_numbers", "input": {"a": 5, "b": 3}}
# MAGIC     ],
# MAGIC     stop_reason="tool_use"
# MAGIC )
# MAGIC ```
# MAGIC
# MAGIC Then check:
# MAGIC ```python
# MAGIC if response.stop_reason == "tool_use":
# MAGIC     # Extract and execute
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,💡 Hint 2 - Extraction
# MAGIC %md
# MAGIC ## 💡 Hint 2: Extract Tool Info
# MAGIC
# MAGIC To get the tool info:
# MAGIC
# MAGIC ```python
# MAGIC tool_block = response.content[0]  # First content block
# MAGIC tool_name = tool_block["name"]     # "add_numbers"
# MAGIC tool_input = tool_block["input"]   # {"a": 5, "b": 3}
# MAGIC ```
# MAGIC
# MAGIC Then call the function:
# MAGIC ```python
# MAGIC result = add_numbers(**tool_input)  # ** unpacks the dict
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,✋ Try Exercise 4 First!
# MAGIC %md
# MAGIC ---
# MAGIC ## ✋ Stop! Try the exercise yourself first!
# MAGIC
# MAGIC **Don't scroll down yet!** The solution is at the **very end of the notebook** in the Solutions section.
# MAGIC
# MAGIC This is where your agent becomes truly agentic! Try it yourself!
# MAGIC
# MAGIC ---

# COMMAND ----------

# DBTITLE 1,PART 5: Create Your Own Tool
# MAGIC %md
# MAGIC # PART 5: CREATE YOUR OWN TOOL 🎨
# MAGIC
# MAGIC ## Exercise 5: Design Your Custom Tool
# MAGIC
# MAGIC **Goal:** Build a tool of YOUR choice and integrate it into an agent!
# MAGIC
# MAGIC **Ideas to choose from:**
# MAGIC * `reverse_string` - reverses text (input: text)
# MAGIC * `find_max` - finds largest number in a list (input: numbers array)
# MAGIC * `temperature_converter` - converts C to F or vice versa (input: value, from_unit, to_unit)
# MAGIC * `word_counter` - counts words in text (input: text)
# MAGIC * Or invent your own!
# MAGIC
# MAGIC **Your Task:**
# MAGIC Pick ONE tool idea and:
# MAGIC 1. Define the tool dictionary (name, description, input_schema)
# MAGIC 2. Write the Python function that implements it
# MAGIC 3. Create an agent that uses your tool
# MAGIC 4. Test it!
# MAGIC
# MAGIC **Challenge yourself:**
# MAGIC Can you make it handle multiple tools? Can you make it loop multiple times?
# MAGIC
# MAGIC This is YOUR creation - have fun with it! 🚀

# COMMAND ----------

# DBTITLE 1,YOUR CODE: Tool Definition
# Step 1: Define YOUR tool
# Choose one of the ideas or create your own!

my_custom_tool = {
    # Your tool definition here!
    "name": "",
    "description": "",
    "input_schema": {
        # Your input schema here
    }
}

print("My tool:", my_custom_tool.get("name"))

# COMMAND ----------

# DBTITLE 1,YOUR CODE: Tool Function
# Step 2: Implement YOUR tool function

def my_tool_function():
    # Your implementation here!
    pass

# Test your function
print("Testing my tool...")
# Add your test here

# COMMAND ----------

# DBTITLE 1,YOUR CODE: Complete Agent
# Step 3: Build an agent that uses YOUR tool

def my_custom_agent():
    # 1. Create a response with YOUR tool
    
    # 2. Check stop_reason
    
    # 3. Execute YOUR tool
    
    # 4. Return the result
    
    pass

# Test your agent!
result = my_custom_agent()
print("My agent returned:", result)

# COMMAND ----------

# DBTITLE 1,💡 Hint - Example: Reverse String
# MAGIC %md
# MAGIC ## 💡 Hint: Complete Example (reverse_string)
# MAGIC
# MAGIC Here's ONE example to inspire you. Pick a DIFFERENT tool!
# MAGIC
# MAGIC **Tool Definition:**
# MAGIC ```python
# MAGIC {
# MAGIC     "name": "reverse_string",
# MAGIC     "description": "Reverses the order of characters in a string",
# MAGIC     "input_schema": {
# MAGIC         "type": "object",
# MAGIC         "properties": {
# MAGIC             "text": {"type": "string", "description": "The text to reverse"}
# MAGIC         },
# MAGIC         "required": ["text"]
# MAGIC     }
# MAGIC }
# MAGIC ```
# MAGIC
# MAGIC **Function:**
# MAGIC ```python
# MAGIC def reverse_string(text):
# MAGIC     return text[::-1]
# MAGIC ```
# MAGIC
# MAGIC **Agent:**
# MAGIC ```python
# MAGIC response = MockResponse(
# MAGIC     content=[{"type": "tool_use", "name": "reverse_string", "input": {"text": "hello"}}],
# MAGIC     stop_reason="tool_use"
# MAGIC )
# MAGIC if response.stop_reason == "tool_use":
# MAGIC     result = reverse_string(**response.content[0]["input"])
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,Congratulations! 🎉
# MAGIC %md
# MAGIC # 🎉 CONGRATULATIONS! YOU'VE BUILT AN AGENT!
# MAGIC
# MAGIC ## What You've Accomplished:
# MAGIC
# MAGIC ✅ **Part 1:** Defined a tool with proper schema  
# MAGIC ✅ **Part 2:** Created a mock response object  
# MAGIC ✅ **Part 3:** Built an agentic loop with stop_reason checking  
# MAGIC ✅ **Part 4:** Added tool execution capabilities  
# MAGIC ✅ **Part 5:** Designed and implemented your own custom tool  
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## The Core Patterns You've Learned:
# MAGIC
# MAGIC ### 1. Tool Definition Pattern
# MAGIC ```python
# MAGIC {
# MAGIC     "name": "tool_name",
# MAGIC     "description": "What it does",
# MAGIC     "input_schema": {"type": "object", "properties": {...}, "required": [...]}
# MAGIC }
# MAGIC ```
# MAGIC
# MAGIC ### 2. Stop Reason Pattern (THE KEY!)
# MAGIC ```python
# MAGIC if response.stop_reason == "tool_use":
# MAGIC     # Execute tools and continue
# MAGIC elif response.stop_reason == "end_turn":
# MAGIC     # Return final answer
# MAGIC ```
# MAGIC
# MAGIC ### 3. Tool Execution Pattern
# MAGIC ```python
# MAGIC tool_block = response.content[0]
# MAGIC tool_name = tool_block["name"]
# MAGIC result = execute_tool(**tool_block["input"])
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## What's Next?
# MAGIC
# MAGIC ### Ready for More? Try These Challenges:
# MAGIC
# MAGIC 1. **Multi-Tool Agent:** Make an agent that can choose between multiple tools
# MAGIC 2. **Real Loop:** Add a `for` loop so the agent can call tools multiple times
# MAGIC 3. **Message History:** Keep track of previous interactions
# MAGIC 4. **Error Handling:** Add try/except for tool execution failures
# MAGIC 5. **Real API:** Connect to actual Claude API (when you get an API key)
# MAGIC
# MAGIC ### Want to Keep Learning?
# MAGIC
# MAGIC * Check out the companion notebook: **"D1.1 Designing Agentic Loops"** for the full implementation with real patterns
# MAGIC * Study the Claude API documentation
# MAGIC * Build a real project: calculator bot, data analyzer, or research assistant
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## Remember:
# MAGIC
# MAGIC 🧠 **The stop_reason check is EVERYTHING**  
# MAGIC 🔧 **Tools are just Python functions with schemas**  
# MAGIC 🔁 **Agentic loops = check, execute, repeat**  
# MAGIC
# MAGIC **You now understand the foundation of how AI agents work!**
# MAGIC
# MAGIC Keep building, keep learning, and most importantly - have fun! 🚀
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC *Ready to test your knowledge? Try the exam-style questions in the next notebook!*

# COMMAND ----------

# DBTITLE 1,Bonus: Quick Reference Card
# BONUS: Quick Reference Card
# Copy this for your future projects!

print("="*70)
print("AGENTIC LOOP QUICK REFERENCE")
print("="*70)

print("""

1. TOOL DEFINITION TEMPLATE:
   {
       "name": "my_tool",
       "description": "What it does",
       "input_schema": {
           "type": "object",
           "properties": {
               "param": {"type": "string", "description": "Param description"}
           },
           "required": ["param"]
       }
   }

2. AGENTIC LOOP TEMPLATE:
   MAX_ITERATIONS = 20
   for i in range(MAX_ITERATIONS):
       response = call_model()
       
       if response.stop_reason == "tool_use":
           # Extract and execute tools
           # Add results to message history
           # Continue loop
       
       elif response.stop_reason == "end_turn":
           # Return final answer
           break

3. TOOL EXECUTION TEMPLATE:
   if response.stop_reason == "tool_use":
       for block in response.content:
           if block["type"] == "tool_use":
               tool_name = block["name"]
               tool_input = block["input"]
               result = execute_tool(tool_name, tool_input)

4. STOP REASONS TO HANDLE:
   - "tool_use"    -> Execute tools and continue
   - "end_turn"    -> Return final answer
   - "max_tokens"  -> Handle token limit

""")

print("="*70)
print("✓ You're ready to build production agents!")
print("="*70)

# COMMAND ----------

# DBTITLE 1,=== SOLUTIONS SECTION ===
# MAGIC %md
# MAGIC ---
# MAGIC ---
# MAGIC ---
# MAGIC
# MAGIC # 🔒 SOLUTIONS SECTION
# MAGIC
# MAGIC ## ⚠️ Before You Look...
# MAGIC
# MAGIC **Did you try the exercise yourself?**  
# MAGIC **Did you use the hints?**  
# MAGIC **Did you spend at least 5-10 minutes trying?**
# MAGIC
# MAGIC If not, scroll back up! The learning happens when you struggle through it.
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## Solutions Below ⬇️
# MAGIC
# MAGIC These are complete working solutions for all exercises. Use them to:
# MAGIC * Check your work
# MAGIC * Debug your code
# MAGIC * Understand the patterns
# MAGIC * Learn alternative approaches
# MAGIC
# MAGIC Remember: **Typing code is not the same as understanding it!**
# MAGIC
# MAGIC ---

# COMMAND ----------

# DBTITLE 1,✅ Solution: Exercise 1 - Tool Definition
# ✅ SOLUTION: Exercise 1 - Define the add_numbers tool

add_numbers_tool = {
    "name": "add_numbers",
    "description": "Adds two numbers together and returns the sum. Use this when you need to perform addition.",
    "input_schema": {
        "type": "object",
        "properties": {
            "a": {
                "type": "number",
                "description": "The first number to add"
            },
            "b": {
                "type": "number",
                "description": "The second number to add"
            }
        },
        "required": ["a", "b"]
    }
}

# Test it
print("✓ Tool name:", add_numbers_tool["name"])
print("✓ Tool description:", add_numbers_tool["description"])
print("✓ Required parameters:", add_numbers_tool["input_schema"]["required"])
print("\n🎉 Great job! You've defined your first tool!")

# COMMAND ----------

# DBTITLE 1,✅ Solution: Exercise 2 - MockResponse Class
# ✅ SOLUTION: Exercise 2 - Create the MockResponse class

class MockResponse:
    """Simulates a Claude API response"""
    def __init__(self, content, stop_reason):
        self.content = content
        self.stop_reason = stop_reason
        self.id = "msg_12345"  # In real API, this would be unique

# Test it
test_response = MockResponse(
    content=[{"type": "text", "text": "Hello!"}],
    stop_reason="end_turn"
)

print("✓ Response ID:", test_response.id)
print("✓ Stop reason:", test_response.stop_reason)
print("✓ Content:", test_response.content)
print("\n🎉 Excellent! You've created a mock response object!")

# COMMAND ----------

# DBTITLE 1,✅ Solution: Exercise 3 - Agentic Loop
# ✅ SOLUTION: Exercise 3 - Write a simple agentic loop

def simple_agent_loop():
    """A basic agentic loop that checks stop_reason"""
    
    # Step 1: Get a response (mocked for now)
    response = MockResponse(
        content=[{"type": "text", "text": "The answer is 42"}],
        stop_reason="end_turn"
    )
    
    print(f"Received response with stop_reason: {response.stop_reason}")
    
    # Step 2: Check the stop_reason (THE KEY PATTERN!)
    if response.stop_reason == "end_turn":
        print("✓ Model is done! Returning final answer.")
        return response.content[0]["text"]
    elif response.stop_reason == "tool_use":
        print("Model wants to use a tool (we'll add this next!)")
        return "Tool use not implemented yet"
    
    return "Unknown stop reason"

# Test it
result = simple_agent_loop()
print("\n🎉 Final result:", result)
print("\n✓ You've built the core of an agentic loop!")
print("  The stop_reason check is what makes agents work!")

# COMMAND ----------

# DBTITLE 1,✅ Solution: Exercise 4 - Tool Execution
# ✅ SOLUTION: Exercise 4 - Agent with tool execution

def agent_with_tool_execution():
    """Agent that can execute tools"""
    
    # Step 1: Create a response with tool_use
    response = MockResponse(
        content=[
            {
                "type": "tool_use",
                "name": "add_numbers",
                "input": {"a": 5, "b": 3}
            }
        ],
        stop_reason="tool_use"
    )
    
    print(f"Received response with stop_reason: {response.stop_reason}")
    
    # Step 2: Check stop_reason
    if response.stop_reason == "tool_use":
        print("✓ Model wants to use a tool!")
        
        # Step 3: Extract tool information
        tool_block = response.content[0]
        tool_name = tool_block["name"]
        tool_input = tool_block["input"]
        
        print(f"  Tool: {tool_name}")
        print(f"  Input: {tool_input}")
        
        # Step 4: Execute the tool
        if tool_name == "add_numbers":
            result = add_numbers(**tool_input)  # ** unpacks dict to kwargs
            print(f"  Result: {result}")
            return result
    
    return None

# Test it
result = agent_with_tool_execution()
print("\n🎉 Final answer:", result)
print("\n✓ Amazing! Your agent can now execute tools!")
print("  This is the heart of agentic AI!")

# COMMAND ----------

# DBTITLE 1,✅ Solution: Exercise 5 - Custom Tool Example
# ✅ SOLUTION EXAMPLE: Exercise 5 - Temperature Converter
# (You should create your OWN tool, not copy this!)

# Tool definition
temperature_tool = {
    "name": "convert_temperature",
    "description": "Converts temperature between Celsius and Fahrenheit",
    "input_schema": {
        "type": "object",
        "properties": {
            "value": {"type": "number", "description": "Temperature value to convert"},
            "from_unit": {"type": "string", "enum": ["C", "F"], "description": "Source unit"},
            "to_unit": {"type": "string", "enum": ["C", "F"], "description": "Target unit"}
        },
        "required": ["value", "from_unit", "to_unit"]
    }
}

# Tool function
def convert_temperature(value, from_unit, to_unit):
    """Convert temperature between C and F"""
    if from_unit == to_unit:
        return value
    
    if from_unit == "C" and to_unit == "F":
        return (value * 9/5) + 32
    elif from_unit == "F" and to_unit == "C":
        return (value - 32) * 5/9
    
    return "Invalid units"

# Agent using the tool
def temperature_agent():
    """Agent that converts temperatures"""
    
    response = MockResponse(
        content=[
            {
                "type": "tool_use",
                "name": "convert_temperature",
                "input": {"value": 100, "from_unit": "C", "to_unit": "F"}
            }
        ],
        stop_reason="tool_use"
    )
    
    if response.stop_reason == "tool_use":
        tool_block = response.content[0]
        result = convert_temperature(**tool_block["input"])
        return f"{tool_block['input']['value']}°{tool_block['input']['from_unit']} = {result}°{tool_block['input']['to_unit']}"
    
    return None

# Test
result = temperature_agent()
print("✓ Result:", result)
print("\n🎉 Congratulations! You've built your own custom tool!")
