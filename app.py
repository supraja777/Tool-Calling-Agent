from langgraph.graph import START, END, StateGraph
from langgraph.prebuilt import tools_condition, ToolNode
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from typing import List, Sequence, TypedDict

from langgraph.graph import MessagesState

from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

# -------------------------
# LLM
# -------------------------
llm = ChatGroq(model="llama-3.3-70b-versatile")

# -------------------------
# TOOLS
# -------------------------

def multiply(a: int, b: int) -> int:
    """Multiply a and b
    Args: 
        a: first int
        b: second int
    """

    return a * b

def add(a: int, b: int) -> int:
    """Add two integers -
    
    Args: 
        a (int): first number
        b (int): second number

    Returns:
        int: sum
    """

    return a + b

def divide(a: int, b: int) -> int:
    """Divide a by b
    Args: 
        a: first int
        b: second int
    """

    return a / b

tools = [add, multiply, divide]

# Binding tools to LLM
llm_with_tools = llm.bind_tools(tools)

# System Message
sys_msg = SystemMessage(content = "You are a helpful assistant tasked with performing arithmetic on a set of inputs.")

# Node
def assistant(state: MessagesState):
    return {"messages": [llm_with_tools.invoke([sys_msg] + state["messages"])]}

# Graph
builder = StateGraph(MessagesState)

# Define the nodes
builder.add_node("assistant", assistant)
builder.add_node("tools", ToolNode(tools))

# Define edges
builder.add_edge(START, "assistant")
builder.add_conditional_edges(
    "assistant",
    # If the latest message (result) from assistant is a tool call -> tools_condition routes to tools
    # If the latest message (result) from assistant is not a tool call -> tools_condition routes to END
    tools_condition
)
builder.add_edge("tools", "assistant")
graph = builder.compile()

messages = [HumanMessage(content = "Add 3 and 4. Multiply the output by 2 and divide the result by 1")]
result = graph.invoke({"messages" : messages})

for m in result["messages"]:
    m.pretty_print()
