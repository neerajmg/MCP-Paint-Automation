"""
Agentic MCP Client for Paint Automation
This script uses an AI agent to automatically control Paint through MCP tools
"""

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import asyncio
from anthropic import Anthropic
import os

# Initialize Anthropic client for the AI agent
# You'll need to set your API key as an environment variable
client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

async def main():
    """Main function that runs the agentic Paint automation"""
    
    # Create server parameters for stdio connection to our MCP server
    server_params = StdioServerParameters(
        command="python",
        args=["mcp_server_image.py"]
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize the connection to MCP server
            await session.initialize()
            print("✅ Connected to MCP server")
            print("=" * 60)

            # Get available tools from the server
            available_tools = await session.list_tools()
            print(f"📋 Available tools: {len(available_tools.tools)} tools found")
            for tool in available_tools.tools:
                print(f"  - {tool.name}: {tool.description}")
            print("=" * 60)

            # Convert MCP tools to Anthropic format
            tools_for_anthropic = []
            for tool in available_tools.tools:
                tool_def = {
                    "name": tool.name,
                    "description": tool.description or "",
                    "input_schema": tool.inputSchema
                }
                tools_for_anthropic.append(tool_def)

            # The high-level task we want the agent to complete
            user_task = """
            Create a professional drawing for Microsoft Paint that includes:
            - A rectangle shape
            - The text "Hello MCP!" inside the rectangle
            
            Use the available MCP tools to generate the drawing programmatically,
            then open it in Paint automatically.
            
            Choose appropriate dimensions and positioning for a clear, centered result.
            """

            print("\n🎯 AGENT TASK:")
            print(user_task)
            print("=" * 60)
            print("\n🤖 Starting AI Agent...\n")

            # Initialize messages for the agent
            messages = [
                {
                    "role": "user",
                    "content": user_task
                }
            ]

            # Agent loop - the AI will keep working until task is complete
            max_iterations = 10
            iteration = 0

            while iteration < max_iterations:
                iteration += 1
                print(f"\n🔄 Agent Iteration {iteration}")
                print("-" * 60)

                # Call Claude to decide what to do next
                response = client.messages.create(
                    model="claude-3-5-sonnet-20241022",
                    max_tokens=4096,
                    tools=tools_for_anthropic,
                    messages=messages
                )

                print(f"Agent response - Stop reason: {response.stop_reason}")

                # Process the response
                if response.stop_reason == "end_turn":
                    # Agent is done!
                    final_response = next(
                        (block.text for block in response.content if hasattr(block, "text")),
                        None
                    )
                    print("\n" + "=" * 60)
                    print("✅ AGENT COMPLETED TASK!")
                    print("=" * 60)
                    if final_response:
                        print(f"\n{final_response}")
                    break

                elif response.stop_reason == "tool_use":
                    # Agent wants to use a tool
                    # Add assistant's response to messages
                    messages.append({
                        "role": "assistant",
                        "content": response.content
                    })

                    # Execute each tool the agent wants to use
                    tool_results = []
                    for block in response.content:
                        if block.type == "tool_use":
                            tool_name = block.name
                            tool_args = block.input

                            print(f"\n🔧 Executing tool: {tool_name}")
                            print(f"   Arguments: {tool_args}")

                            try:
                                # Call the MCP tool
                                result = await session.call_tool(tool_name, arguments=tool_args)
                                
                                # Extract result text
                                result_text = ""
                                if hasattr(result, 'content') and result.content:
                                    if isinstance(result.content, list):
                                        result_text = result.content[0].text if result.content else "Tool executed successfully"
                                    else:
                                        result_text = str(result.content)
                                else:
                                    result_text = str(result)

                                print(f"   ✅ Result: {result_text}")

                                # Add tool result for the agent
                                tool_results.append({
                                    "type": "tool_result",
                                    "tool_use_id": block.id,
                                    "content": result_text
                                })

                            except Exception as e:
                                error_msg = f"Error executing tool: {str(e)}"
                                print(f"   ❌ {error_msg}")
                                tool_results.append({
                                    "type": "tool_result",
                                    "tool_use_id": block.id,
                                    "content": error_msg,
                                    "is_error": True
                                })

                    # Add tool results to messages
                    messages.append({
                        "role": "user",
                        "content": tool_results
                    })

                else:
                    print(f"⚠️ Unexpected stop reason: {response.stop_reason}")
                    break

            if iteration >= max_iterations:
                print("\n⚠️ Maximum iterations reached. Agent stopped.")

            print("\n" + "=" * 60)
            print("🎨 Check Paint to see your automated drawing!")
            print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
