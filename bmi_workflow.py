from langgraph.graph import StateGraph, START,END
from typing import TypedDict

#define state
class BMIState(TypedDict):
    weight_kg: float
    height_m: float
    bmi: float

def calculate_bmi(state: BMIState) -> BMIState:
    weight = state['weight_kg']
    height = state['height_m']

    bmi = weight/(height**2)

    state['bmi'] = round(bmi, 2)
    return state

#define graph
graph = StateGraph(BMIState)

#add nodes to graph
graph.add_edge(START, 'calculate_bmi')
graph.add_edge('calculate_bmi', END)

#compile the graph
workflow = graph.compile()

#execute the graph
final = workflow.invoke({'weight_kg':40, 'height_m':1.72})
print(final)