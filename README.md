CPU Scheduling Visualizer
An interactive Python web application that solves CPU scheduling numericals and visualizes process execution using Gantt charts. The project was developed to help students understand Operating Systems scheduling concepts and prepare for examinations.
Live Demo
Open CPU Scheduling Visualizer
Supported Algorithms
Algorithm	Description
FCFS (First Come First Serve)	Executes processes in arrival order.
SJF (Shortest Job First)	Selects the available process with the shortest burst time; non-preemptive.
SRTF (Shortest Remaining Time First)	Preemptive SJF; selects the available process with the shortest remaining execution time.


Features
- Dynamic process count, arrival time and burst time inputs
- Automatic calculation of completion time, turnaround time, waiting time and response time
- Average turnaround time and waiting time
- CPU utilization and idle time handling
- Graphical Gantt charts and formatted results tables
- Browser-based interface
Technologies Used
Technology	Purpose
Python	Scheduling algorithms and calculations
Streamlit	Web interface
Pandas	Results tables
Matplotlib	Gantt chart visualization
GitHub	Source code hosting
Streamlit Community Cloud	Web application deployment


Project Structure
.
├── fcfs.py          # FCFS scheduling logic
├── sjf.py           # Non-preemptive SJF logic
├── sjfpremtion.py   # SRTF scheduling logic
├── gui.py           # Streamlit interface
├── requirements.txt # Python dependencies
└── README.md        # Project documentation
Run Locally
1. Download or clone this repository and open its folder in a terminal.
2. Install the dependencies:
   python -m pip install -r requirements.txt
3. Start the application:
   python -m streamlit run gui.py
4. Open the local URL displayed in the terminal.
How to Use
1. Select FCFS, SJF or SRTF.
2. Enter the number of processes.
3. Enter each process's arrival time (AT) and burst time (BT).
4. Click Solve to view the results, averages and Gantt chart.
Scheduling Formulas
Metric	Formula
Completion Time (CT)	Time at which a process finishes
Turnaround Time (TAT)	CT − AT
Waiting Time (WT)	TAT − BT
Response Time (RT)	First starting time − AT
Average TAT	Total TAT / Number of processes
Average WT	Total WT / Number of processes
CPU Utilization	(Total burst time / Final completion time) × 100%


Example
Process	AT	BT
P1	0	7
P2	2	3
P3	4	1


Expected results using SRTF:
Process	CT	TAT	WT	RT
P1	11	11	4	0
P2	5	3	0	0
P3	6	2	1	1


| P1 | P2 | P3 | P1 |
0    2    5    6    11
Average TAT: 5.33 | Average WT: 1.67 | CPU utilization: 100%
Assumptions
- Single CPU, integer arrival times and positive integer burst times.
- No context-switching overhead or I/O blocking.
- CPU utilization is measured from time zero to the final completion time.
- Equal scheduling priorities (burst or remaining time) are resolved by arrival order, with input order breaking identical arrival times.
Future Scope
- Round Robin and Priority Scheduling
- Side-by-side algorithm comparison
- Step-by-step explanations of scheduling numericals
About
An educational BCA project demonstrating CPU scheduling, Python programming and web application development.
