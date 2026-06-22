    # Airline Dynamic Pricing using Reinforcement Learning #

    # Project Overview
      This project uses Q-Learning to optimize airline ticket prices based on demand and seat availability.

     # Q-Learning Agent Project #
     Project Overview
     This project implements a Q-Learning Agent using Reinforcement Learning in Python. The agent learns to navigate a 10×10 grid environment and reach a predefined goal position by maximizing rewards through trial and error.

     Objective

     The objective of this project is to demonstrate the working of the Q-Learning algorithm, where an agent learns the optimal path to reach a target location in a grid world environment.

     #Technologies Used #
     Python
     NumPy
     Matplotlib  

     # Project Structure #
     qlearning_agent.py – Contains the implementation of the Q-Learning Agent.
     train.py – Main training script that runs the learning process.
     requirements.txt – Lists the required Python libraries.
     README.md – Project documentation.
     results.png – Output graph showing training performance.
     
     # Working of the Project # 
       The agent starts from a random position in the grid.
       The goal is located at the bottom-right corner of the grid.
       The agent can perform five actions:
       Up
       Down
       Left
       Right
       Stay
      # The agent receives #
      +10 reward for reaching the goal.
      -0.1 penalty for each normal step.

      A Q-table is used to store and update action values.
      Using the Q-Learning algorithm, the agent gradually learns the best path to the goal.
      
       # Output # 
       The training process runs for 100 episodes. After training, a graph is generated showing the total reward obtained in each episode. The graph demonstrates that the agent's performance improves over time as it learns the optimal strategy. 
      
        # Q-Learning Agent Project, you can show the project structure like this:

        QLEARNING_PROJECT/
         │
         ├── qlearning_agent.py      # Q-Learning agent implementation
         ├── train.py                # Training and execution script
         ├── requirements.txt        # Required Python libraries
         ├── README.md               # Project documentation
         ├── results.png             # Output graph
         │   
         ├── __pycache__/            # Python cache files (auto-generated)
         └── .venv/                  # Virtual environment (optional).