# Automatic Control Theory

**English** · [Français](README.fr.md) · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

[**Kim Phuc Tran**](https://sites.google.com/view/kim-phuc-tran)  
*Automatic Control Theory. From feedback fundamentals to AI-enabled systems* · 2026

- **English student edition (251 pages)** · [Read online](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf) · [Download PDF](https://raw.githubusercontent.com/kimphuctran/automatic-control-theory/master/textbook/Automatic_Control_Theory_Student.pdf)
- **Vietnamese student edition (259 pages)** · [Read online](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf) · [Download PDF](https://raw.githubusercontent.com/kimphuctran/automatic-control-theory/master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf)

[Explore the lab](https://kimphuctran.github.io/automatic-control-theory/?lang=en) · [Stability simulator](https://kimphuctran.github.io/automatic-control-theory/stability.html?lang=en) · [Download the labs](https://kimphuctran.github.io/automatic-control-theory/Python_Labs.zip)

Predict a result, run the experiment and change one assumption. In your report distinguish a proof, a numerical check and an observation.

**Circuit Theory · Expanded 2026 monograph** · [English book](https://kimphuctran.github.io/automatic-control-theory/circuit-theory/) · [Tiếng Việt](https://kimphuctran.github.io/automatic-control-theory/circuit-theory/vi/) · [RC experiment](https://kimphuctran.github.io/automatic-control-theory/circuit-theory/lab/) · [Bilingual LaTeX source](circuit-theory/src/Circuit_Theory_Springer_LaTeX.zip) · [Research bridge and teaching materials](circuit-theory/) · [Chapter 14 bridge lab (Colab)](https://colab.research.google.com/github/kimphuctran/automatic-control-theory/blob/master/circuit-theory/lab/Bridge_Record29_EN.ipynb)

## Robot control · 21 / 24

Extend Labs 21 and 24. Change the sample period, payload and torque limit of a pick-and-place arm. Then test whether a humanoid can recover when every step takes 10 ms longer. Compare a local pole test with constrained simulation and identify the boundary of the recovery region.

[**Industrial arm**](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=en&case=arm) · [**Humanoid balance**](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=en&case=humanoid)  
Lecture notes · [PDF EN](https://kimphuctran.github.io/automatic-control-theory/robotics/Control_EN.pdf) · [PDF VI](https://kimphuctran.github.io/automatic-control-theory/robotics/Control_VI.pdf) · [Python](robotics/robot_control.py) · [Colab](https://colab.research.google.com/github/kimphuctran/automatic-control-theory/blob/master/robotics/Robot_Control.ipynb) · [Jupyter](robotics/Robot_Control.ipynb)

## Teaching, writing and revision history

From 2009 to 2018, I taught the following courses at Phan Chau Trinh University (PCT) and Dong A University (UDA).

- Engineering Mathematics
- Circuit Theory
- Automatic Control Theory
- Industrial Automatic Control Devices
- Digital Signal Processing and Telecommunications (including information theory)

**2009 · Original course notes**

I wrote my first lecture notes for *Automatic Control Theory* in 2009.

**2009–2012 · Teaching**

I taught this course from 2009 through 2012. A question from classical control still runs through the book. How can we tell whether an apparently good response will remain stable when we change the gain, the load or the sampling period?

**2014–2018 · Editing and completion**

From 2014 through August 2018 I edited and completed the core teaching materials.

**December 2026 · Final editing, selected updates and public release**

In December 2026 I revised the manuscript, updated selected examples and published the English and Vietnamese student editions.

Both student editions contain 40 chapters and 160 exercises. The code and the 40 notebooks are shared.

The foundations were developed from 2009 to August 2018. I published them after minor editorial corrections. The new chapters extend that course with design studies and numerical experiments.

**31–35 · Digital control and predictive design**  
Z-transform and memory · RST pole placement · Digital PID and quantisation · From minimum variance to MPC · Multivariable offset-free MPC

**36–40 · Fuzzy control, sliding modes and robustness**  
Fuzzy control and Mamdani rules · Takagi–Sugeno stability · Sliding mode control · Sampled sliding and super-twisting · Tube MPC and bounded errors

[Poles and delay](https://kimphuctran.github.io/automatic-control-theory/digital.html?lang=en)


## Research perspective

The new research chapters and Python experiments reflect my later work. Part VI connects actuator limits, statistical process monitoring and decentralised control to Human-Centered Learning Mechanics (HCLM). A policy can reduce errors from 78 to 45 while making six new mistakes in situations with poor visibility. What would justify releasing it?

**The next feedback loop** · [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=234) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=241)

In the closing essay I trace the path from measurement error and control charts to the design of learning updates that engineers can test, limit or stop.

Research projects  
[HCLM](https://github.com/kimphuctran/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE) · [Directional MPC](https://github.com/kimphuctran/directional-mpc) · [Digital actuation](https://github.com/kimphuctran/exact-digital-actuation-budgets) · [SPM](https://github.com/kimphuctran/budgeted-post-run-review) · [Witsenhausen](https://github.com/kimphuctran/witsenhausen-projected-proximal) · [TEX-KNOW](https://github.com/kimphuctran/TEX-KNOW) · [MIPST-KNOW](https://github.com/kimphuctran/MIPST-KNOW) · [Autonomy Frontier](https://github.com/kimphuctran/autonomy-frontier-theorem)

[Teaching record](https://sites.google.com/view/kim-phuc-tran#h.4tq8yq7n190f) · [Run all 40 experiments](run_all.py)

## Python experiments

Use Python 3.12. Extract the archive and open a terminal beside the requirements file. Create a virtual environment and activate it. Run the following commands.

~~~sh
python -m pip install -r requirements.txt
python labs/lab01.py
python run_all.py
~~~

Each script saves a PDF in the figures folder. To open notebooks, install JupyterLab with the last two commands below in the same environment. All data are synthetic. These exercises have no connection to real actuators.

~~~sh
python -m pip install jupyterlab
python -m jupyterlab
~~~

| # | PDF | Question | Code | Notebook |
|---|---|---|---|---|
| 01 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=10) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=10) | **Thermal feedback** · When heat loss increases by 4 W, how far does each equilibrium shift? | [Python](labs/lab01.py) | [Jupyter](notebooks/notebook01.ipynb) |
| 02 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=14) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=14) | **Feedback paths** · Which test input detects a reversed sensor-noise sign in the output equation? | [Python](labs/lab02.py) | [Jupyter](notebooks/notebook02.ipynb) |
| 03 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=19) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=19) | **Zeros and overshoot** · How does moving the zero from −4 to +4 change the initial motion? | [Python](labs/lab03.py) | [Jupyter](notebooks/notebook03.ipynb) |
| 04 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=23) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=24) | **Root locus** · How many poles cross into the right half-plane as K increases from 5.9 to 6.1? | [Python](labs/lab04.py) | [Jupyter](notebooks/notebook04.ipynb) |
| 05 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=28) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=30) | **Nyquist and delay** · What delay consumes the entire phase margin at the gain crossover? | [Python](labs/lab05.py) | [Jupyter](notebooks/notebook05.ipynb) |
| 06 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=33) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=35) | **Integrator windup** · Why does ordinary PI control still request full power after the target drops at 12 s? | [Python](labs/lab06.py) | [Jupyter](notebooks/notebook06.ipynb) |
| 07 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=39) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=41) | **Pole placement** · What happens to peak force when the poles move from −3 and −2 to −6 and −4? | [Python](labs/lab07.py) | [Jupyter](notebooks/notebook07.ipynb) |
| 08 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=43) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=46) | **Sampling and stability** · Why does the sampled stage behave differently at periods of 0.35 s and 0.45 s? | [Python](labs/lab08.py) | [Jupyter](notebooks/notebook08.ipynb) |
| 09 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=48) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=51) | **Velocity estimation** · How much does the Kalman filter reduce velocity RMSE relative to backward differences? | [Python](labs/lab09.py) | [Jupyter](notebooks/notebook09.ipynb) |
| 10 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=53) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=56) | **Local Lyapunov analysis** · At radius 1.5, what bound on the decay of the Lyapunov function follows from the matrix P? | [Python](labs/lab10.py) | [Jupyter](notebooks/notebook10.ipynb) |
| 11 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=58) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=62) | **Optimal feedback** · How close is the minimum cost on the gain grid to the Riccati solution? | [Python](labs/lab11.py) | [Jupyter](notebooks/notebook11.ipynb) |
| 12 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=63) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=67) | **Constrained MPC** · Starting at state 3, why are all four inputs in the first optimal plan equal to −1? | [Python](labs/lab12.py) | [Jupyter](notebooks/notebook12.ipynb) |
| 13 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=69) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=74) | **Digital thermal control** · At a sample period of 1 s, which gain makes the digital pole reach −1? | [Python](labs/lab13.py) | [Jupyter](notebooks/notebook13.ipynb) |
| 14 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=74) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=79) | **Frequency grids** · Does a delay of 0.45 s exceed the first critical delay calculated from the phase margin? | [Python](labs/lab14.py) | [Jupyter](notebooks/notebook14.ipynb) |
| 15 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=78) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=83) | **MPC with CVXPY** · Why is a four-step plan feasible from 3 but infeasible from 3.5? | [Python](labs/lab15.py) | [Jupyter](notebooks/notebook15.ipynb) |
| 16 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=83) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=88) | **System identification** · How does changing the probe amplitude from 0 to 0.3 affect the data rank and validation error? | [Python](labs/lab16.py) | [Jupyter](notebooks/notebook16.ipynb) |
| 17 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=87) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=92) | **Neural feedback** · How does limiting the correction’s Lipschitz bound to 0.35 change the local pole? | [Python](labs/lab17.py) | [Jupyter](notebooks/notebook17.ipynb) |
| 18 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=91) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=96) | **Policy iteration** · Starting at gain 0.3, how close is the learned gain to the LQR gain after six updates? | [Python](labs/lab18.py) | [Jupyter](notebooks/notebook18.ipynb) |
| 19 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=95) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=101) | **Switched systems** · How does increasing the off-diagonal entry from 0.4 to 0.8 change the two-step spectral radius? | [Python](labs/lab19.py) | [Jupyter](notebooks/notebook19.ipynb) |
| 20 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=100) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=106) | **Action filtering** · With disturbances bounded by 0.08, how does a contraction factor of 0.8 affect the final state magnitude? | [Python](labs/lab20.py) | [Jupyter](notebooks/notebook20.ipynb) |
| 21 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=105) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=111) | **Robot joint friction** · Why does applying the fitted friction compensation without a limit increase joint energy? | [Python](labs/lab21.py) | [Jupyter](notebooks/notebook21.ipynb) |
| 22 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=110) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=116) | **Factory dispatch** · What happens to the error norm when each dispatch mode is held for three periods? | [Python](labs/lab22.py) | [Jupyter](notebooks/notebook22.ipynb) |
| 23 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=115) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=121) | **Vehicle path tracking** · At 3 m per sample, how does a one-sample image delay change the spectral radius? | [Python](labs/lab23.py) | [Jupyter](notebooks/notebook23.ipynb) |
| 24 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=120) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=126) | **Humanoid balance** · With a reach of 0.30 m, why do initial offsets of 0.20 m and 0.21 m lead to different outcomes? | [Python](labs/lab24.py) | [Jupyter](notebooks/notebook24.ipynb) |
| 25 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=125) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=131) | **Supply chain replenishment** · How does using the fitted demand forecast instead of a zero forecast change order variance? | [Python](labs/lab25.py) | [Jupyter](notebooks/notebook25.ipynb) |
| 26 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=131) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=137) | **A drying deadline** · Can spare capacity on the spray valve help a fabric dry in five samples? | [Python](labs/lab26.py) | [Jupyter](notebooks/notebook26.ipynb) |
| 27 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=138) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=144) | **Monitoring a closed loop** · How can the same thermometer readings hide a one-kelvin difference in specimen temperature? | [Python](labs/lab27.py) | [Jupyter](notebooks/notebook27.ipynb) |
| 28 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=145) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=151) | **Decentralised control** · Why would one station move a part further from its target to help the next station? | [Python](labs/lab28.py) | [Jupyter](notebooks/notebook28.ipynb) |
| 29 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=152) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=158) | **HCLM and feedback stability** · How can an update lower the task loss yet move delayed poles towards instability? | [Python](labs/lab29.py) | [Jupyter](notebooks/notebook29.ipynb) |
| 30 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=158) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=164) | **Evidence for autonomy** · Would you approve 45 errors instead of 78 if six new errors occur under occlusion? | [Python](labs/lab30.py) | [Jupyter](notebooks/notebook30.ipynb) |
| 31 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=165) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=172) | **Z-transform and memory** · Why can a filtered reading peak one sample after a pulse ends? | [Python](labs/lab31.py) | [Jupyter](notebooks/notebook31.ipynb) |
| 32 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=173) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=180) | **RST pole placement** · What happens to the assigned poles when the processor adds one delay? | [Python](labs/lab32.py) | [Jupyter](notebooks/notebook32.ipynb) |
| 33 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=181) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=188) | **Digital PID and quantisation** · How can the output settle at 0.40 when the command grid allows 0.45? | [Python](labs/lab33.py) | [Jupyter](notebooks/notebook33.ipynb) |
| 34 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=187) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=194) | **From minimum variance to MPC** · How do move limits change the first two decisions in a predictive plan? | [Python](labs/lab34.py) | [Jupyter](notebooks/notebook34.ipynb) |
| 35 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=194) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=201) | **Multivariable offset-free MPC** · How can we remove a steady tracking error when two loops share actuators? | [Python](labs/lab35.py) | [Jupyter](notebooks/notebook35.ipynb) |
| 36 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=201) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=208) | **Fuzzy control and Mamdani rules** · How do overlapping rules and defuzzification change the command near equilibrium? | [Python](labs/lab36.py) | [Jupyter](notebooks/notebook36.ipynb) |
| 37 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=208) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=215) | **Takagi–Sugeno stability** · Which cross terms must a common Lyapunov test cover when two feedback rules blend? | [Python](labs/lab37.py) | [Jupyter](notebooks/notebook37.ipynb) |
| 38 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=214) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=221) | **Sliding mode control** · What disturbance bound makes the reaching argument valid for a positioning stage? | [Python](labs/lab38.py) | [Jupyter](notebooks/notebook38.ipynb) |
| 39 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=221) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=228) | **Sampled sliding and super-twisting** · What remains of the continuous-time guarantee once the input is held between samples? | [Python](labs/lab39.py) | [Jupyter](notebooks/notebook39.ipynb) |
| 40 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=228) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=235) | **Tube MPC and bounded errors** · Compare PI, fuzzy, sliding and tube MPC on the same 41-level drive. Which constraints can you prove? | [Python](labs/lab40.py) | [Jupyter](notebooks/notebook40.ipynb) |

## Project history

My research and teaching in 2016–2023 gave me new ways to explore the stability questions in my 2009 lecture notes. In the materials accompanying the 2026 student editions, I invite readers to change a robot arm’s payload and sampling period and test whether the controller still works.

— Kim Phuc Tran
