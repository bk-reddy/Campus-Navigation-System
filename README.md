
# UMBC Campus Navigation System

## Overview

The UMBC Campus Navigation System is a Python application that demonstrates how graph algorithms can find the shortest route between campus buildings.

## Features

- Select from 13 campus buildings
- Calculate the shortest route using Dijkstra's algorithm
- Calculate model distances and estimated walking times
- Adjust walking speed
- Display step-by-step route details
- Visualize the shortest route on a campus graph

## Technologies Used

- Python
- Streamlit
- NetworkX
- Matplotlib
- Dijkstra's Algorithm

## Installation

Clone the repository:

```bash
git clone https://github.com/bk-reddy/Campus-Navigation-System.git
```

Open the project folder:

```bash
cd Campus-Navigation-System
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## How It Works

Campus buildings are represented as nodes in a weighted graph. Connections between buildings are represented as edges with distances. Dijkstra's algorithm calculates the shortest path between the selected buildings.

## Limitations

The application uses a simplified campus model with illustrative distances and connections. It is an educational project and does not provide verified walking directions.

## Author

Kancharla Bansith Reddy

Computer Science Student at UMBC

## Application Screenshot

![Campus Navigation System](screenshot.png)
