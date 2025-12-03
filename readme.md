# Tool-Enabled Arithmetic Agent

This project demonstrates a **tool-enabled LLM agent** built with **LangGraph** and **Groq**. The agent can perform **multi-step arithmetic** by calling Python tools (add, multiply, divide) based on user instructions.

---

## Features

* **Multi-step tool execution**: Add, multiply, and divide numbers in sequence.
* **LLM integration**: Uses Groq’s LLM for reasoning and tool invocation.
* **Dynamic tool routing**: Automatically calls the right tool based on LLM output.
* **Extensible**: Can add more tools or agent patterns easily.

---

## Workflow Diagram

```mermaid
flowchart TD
    User[User Input] --> Assistant[LLM Assistant Node]
    Assistant -->|Tool Call Detected| Tools[ToolNode]
    Tools --> Assistant
    Assistant -->|Final Answer| End[END]
```

---

## How It Works

1. **User Input**: The agent receives a natural language arithmetic request.
2. **LLM Assistant**: Determines which tool to use for each operation.
3. **ToolNode**: Executes Python functions (`add`, `multiply`, `divide`).
4. **Loop**: The assistant receives tool outputs and continues reasoning until the final answer is produced.

---



