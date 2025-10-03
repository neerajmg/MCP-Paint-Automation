"""
Gmail Agent - Uses MCP to autonomously send emails
"""

import asyncio
import os
from anthropic import Anthropic
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# Initialize Anthropic client
client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

async def run_gmail_agent():
    """Main agent function that connects to Gmail MCP server"""
    
    # Connect to Gmail MCP server
    server_params = StdioServerParameters(
        command="python",
        args=["mcp_server_gmail.py"],
        env=None
    )
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            
            print("🔗 Connecting to Gmail MCP server...")
            await session.initialize()
            
            # List available tools
            tools = await session.list_tools()
            print(f"\n📋 Available tools: {len(tools.tools)} tools found")
            for tool in tools.tools:
                print(f"  - {tool.name}: {tool.description}")
            
            # Prepare MCP tools for Claude
            available_tools = [
                {
                    "name": tool.name,
                    "description": tool.description,
                    "input_schema": tool.inputSchema
                }
                for tool in tools.tools
            ]
            
            # Agent task
            task = """
            You are a helpful email assistant. Please:
            
            1. First, get my email address to confirm authentication
            2. Then send an email to mail.neerajmg@gmail.com with:
               - Subject: "MCP Gmail Agent - Successful Demo"
               - Body: A professional message explaining that this email was sent autonomously by an AI agent using Model Context Protocol (MCP) to interact with Gmail API. Include:
                 * What MCP is (brief explanation)
                 * That this demonstrates agentic automation
                 * That the agent made decisions autonomously
                 * A congratulations message for completing the bonus assignment
            
            Use the tools available to you to accomplish this task.
            """
            
            messages = [{"role": "user", "content": task}]
            
            print(f"\n🎯 TASK: Send automated email via Gmail MCP\n")
            print("=" * 80)
            
            # Agent iteration loop
            iteration = 0
            max_iterations = 10
            
            while iteration < max_iterations:
                iteration += 1
                print(f"\n🔄 Agent Iteration {iteration}")
                print("-" * 80)
                
                # Call Claude
                response = client.messages.create(
                    model="claude-3-5-sonnet-20241022",
                    max_tokens=4096,
                    tools=available_tools,
                    messages=messages
                )
                
                # Add assistant response to messages
                messages.append({"role": "assistant", "content": response.content})
                
                # Check if agent wants to use tools
                if response.stop_reason == "tool_use":
                    tool_results = []
                    
                    for content_block in response.content:
                        if content_block.type == "tool_use":
                            tool_name = content_block.name
                            tool_input = content_block.input
                            
                            print(f"\n🔧 Tool Call: {tool_name}")
                            print(f"   Input: {tool_input}")
                            
                            # Execute the tool via MCP
                            result = await session.call_tool(tool_name, tool_input)
                            
                            print(f"   ✅ Result: {result.content[0].text if result.content else 'No output'}")
                            
                            tool_results.append({
                                "type": "tool_result",
                                "tool_use_id": content_block.id,
                                "content": result.content[0].text if result.content else ""
                            })
                    
                    # Add tool results to messages
                    messages.append({"role": "user", "content": tool_results})
                
                elif response.stop_reason == "end_turn":
                    # Agent completed the task
                    print("\n✅ AGENT COMPLETED TASK!")
                    for content_block in response.content:
                        if hasattr(content_block, "text"):
                            print(f"\n📝 Agent's final message:\n{content_block.text}")
                    break
                
                else:
                    print(f"\n⚠️  Unexpected stop reason: {response.stop_reason}")
                    break
            
            if iteration >= max_iterations:
                print("\n⚠️  Maximum iterations reached")
            
            print("\n" + "=" * 80)
            print("✅ Gmail Agent Session Complete!")

if __name__ == "__main__":
    asyncio.run(run_gmail_agent())
