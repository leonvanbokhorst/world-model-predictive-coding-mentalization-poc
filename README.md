# World Model, Predictive Coding, and Mentalization: A Proof of Concept

This project is a proof-of-concept (PoC) demonstrating how a virtual agent can infer the goals of another agent by observing its actions. It integrates three key concepts from neuroscience, cognitive science, and AI: World Models, Predictive Coding, and Mentalization (Theory of Mind).

## How It Works

The simulation runs in a simple, text-based environment containing two agents: a `TargetAgent` with a hidden goal and a `LearningAgent` that tries to figure out that goal.

### The Scenario

- **Environment**: A virtual room containing a few objects: a table, a chair, a key, a **book**, and a locked box.
- **TargetAgent**: This agent has a hidden goal that is **randomly chosen** at the start of the simulation (e.g., "unlock the box" or "read the book"). It follows a simple plan to achieve its goal, but its initial actions are designed to be **ambiguous** and consistent with multiple possible goals.
- **LearningAgent**: This is our "virtual human." It cannot see the `TargetAgent`'s goal directly. It can only observe the actions the `TargetAgent` performs in the environment.

### The Core Loop: A Predictive Coding Framework

The simulation proceeds in steps, following a cycle that mimics the principles of **Predictive Coding**:

1.  **Observe**: The `LearningAgent` receives a text description of the `TargetAgent`'s action (e.g., "TargetAgent picked up the key from the table.").
2.  **Infer & Generate Prediction Error**: The `LearningAgent` feeds its entire history of observations to a Large Language Model (LLM). It asks the LLM to infer the most likely goal based on this history. The discrepancy between the agent's _previous_ belief and this _new_ inference from the LLM constitutes a **prediction error**.
3.  **Update World Model**: The prediction error drives an update to the `LearningAgent`'s internal **World Model**. The simulation's verbose output clearly shows this process, logging the agent's prior belief, the new evidence, the full prompt sent to the LLM, and the resulting update to its belief.

This loop repeats with each action, allowing the `LearningAgent` to navigate uncertainty and progressively refine its understanding of the other agent's intentions, even when its initial guesses are incorrect.

### Key Concepts Explained

#### 1. World Model

A world model is an internal representation of the external world that an agent uses to understand, predict, and navigate its environment. In our case, the "world" being modeled is not physical space, but the mental state of another agent. The `LearningAgent`'s world model is its current hypothesis about the `TargetAgent`'s goal.

#### 2. Predictive Coding

Popularized by neuroscientist **Karl Friston** (as the Free Energy Principle), this theory suggests the brain is fundamentally a prediction machine. It constantly generates predictions about sensory input and updates its internal models based on the error between its predictions and reality. Our simulation operationalizes this by treating the change in belief as the "prediction error" that forces the agent to update its mental model.

#### 3. LLM-Powered Mentalization (Theory of Mind)

**Mentalization**, or Theory of Mind, is the ability to attribute mental states (like beliefs, desires, and intentions) to others. Instead of programming explicit rules for this complex reasoning, we delegate it to a Large Language Model (`llama3.2` running via Ollama). The LLM's vast, general-purpose knowledge allows it to make common-sense connections (e.g., picking up a key is often related to the goal of unlocking something).

## What We Achieved

This PoC successfully demonstrates a functional, minimalistic agent that:

- Maintains an internal model of another agent's intentions.
- Uses an LLM as a sophisticated engine for mentalization.
- Employs a predictive coding loop to update its beliefs based on new observations, successfully navigating initial ambiguity to find the correct goal.
- Successfully infers the hidden goal of another agent in a randomized, more challenging simulated environment.

## Configuration

You can easily change the local LLM used for inference by editing the `OLLAMA_MODEL` variable in `world_model_poc/config.py`. Any model available in your local Ollama instance (e.g., `llama3.2`, `gemma3`, `gpt-oss`) can be used.

## How to Run the Simulation

1.  **Install `uv`**: Follow the official instructions to install the `uv` Python package manager.
2.  **Install Dependencies**: Initialize the project and create the virtual environment.
    ```bash
    uv init
    uv venv
    ```
3.  **Install the Project**: Install the `world_model_poc` package in editable mode.
    ```bash
    uv pip install -e .
    ```
4.  **Run Ollama**: Ensure you have [Ollama](https://ollama.com/) running and have pulled the necessary model.

    ```bash
    ollama pull llama3.2
    ```

    Or any other model you wish to use (e.g., `ollama pull gpt-oss`).

5.  **Run the Simulation**: Execute the main script as a module.
    ```bash
    uv run python -m world_model_poc.main
    ```
