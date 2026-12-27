# Automatic Control Theory

**English** · [Français](README.fr.md) · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

**Kim Phuc Tran** · [ENSAIT, Université de Lille](https://sites.google.com/view/kim-phuc-tran)  
*Automatic Control Theory. From feedback fundamentals to AI-enabled systems* · 2026

**[English · PDF · 133 pages](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf)** · **[Vietnamese · PDF · 141 pages](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf)**

[Explore the lab](https://kimphuctran.github.io/automatic-control-theory/?lang=en) · [Stability simulator](https://kimphuctran.github.io/automatic-control-theory/stability.html?lang=en) · [Download the labs](https://kimphuctran.github.io/automatic-control-theory/Python_Labs.zip)

Predict a result, run the experiment and change one assumption. In your report distinguish a proof, a numerical check and an observation.

## Teaching, writing and revision history

These lectures were part of the teaching I developed from 2009 to August 2018, before joining ENSAIT in September 2018. After teaching feedback control and industrial automation in Vietnam, I taught Python and machine learning at Université Bretagne Sud. [Teaching record, §1.2.1 (PDF)](https://lilloa.univ-lille.fr/bitstream/handle/20.500.12210/74884/HDR_TRAN_Kim-Phuc.pdf#page=22)

**2009 · Original course notes**

I prepared my first lecture notes for *Lý thuyết điều khiển tự động* (Automatic Control Theory) in 2009, when I was a lecturer at Phan Chau Trinh University in Quang Nam, Vietnam.

**2009–2012 · Teaching**

I taught this course from 2009 through 2012. A question from classical control still runs through the book. How can we tell whether an apparently good response will remain stable when we change the gain, the load or the sampling period?

**2018–2024 · From control to scientific computing**

I joined ENSAIT at Université de Lille in 2018. My engineering teaching connects Python and machine learning with production and inventory decisions. At Lille I began teaching *Machine Learning with Python* for the MADIS doctoral school in 2023 and *Using Python for Research* for ENGSYS in 2024.

**December 2026 · Revised and expanded English manuscript**

The English text develops the course into 25 chapters. It adds constrained and optimal control, Python experiments, machine learning and reinforcement learning. Each new controller faces a stability test. The final five chapters examine industrial robots, smart factories, autonomous vehicles, humanoid balance and supply chains.

The editorial work aligned the notation, numerical examples and exercises across chapters. Each chapter now has a Python script and a Jupyter notebook. The laboratory guides are available in English, French, Dutch and Vietnamese.

The 2026 Vietnamese edition follows the same 25 chapters and 100 exercises, with Vietnamese figures and explanations. The two editions use the same Python programs.

[Teaching record](https://sites.google.com/view/kim-phuc-tran#h.4tq8yq7n190f) · [Verification of the 25 scripts](https://github.com/kimphuctran/automatic-control-theory/actions/runs/51967839929)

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
| 01 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=8) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=8) | **Thermal feedback** · When heat loss increases by 4 W, how far does each equilibrium shift? | [Python](labs/lab01.py) | [Jupyter](notebooks/notebook01.ipynb) |
| 02 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=12) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=13) | **Feedback paths** · Which test input detects a reversed sensor-noise sign in the output equation? | [Python](labs/lab02.py) | [Jupyter](notebooks/notebook02.ipynb) |
| 03 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=17) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=18) | **Zeros and overshoot** · How does moving the zero from −4 to +4 change the initial motion? | [Python](labs/lab03.py) | [Jupyter](notebooks/notebook03.ipynb) |
| 04 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=21) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=23) | **Root locus** · How many poles cross into the right half-plane as K increases from 5.9 to 6.1? | [Python](labs/lab04.py) | [Jupyter](notebooks/notebook04.ipynb) |
| 05 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=25) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=28) | **Nyquist and delay** · What delay consumes the entire phase margin at the gain crossover? | [Python](labs/lab05.py) | [Jupyter](notebooks/notebook05.ipynb) |
| 06 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=30) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=33) | **Integrator windup** · Why does ordinary PI control still request full power after the target drops at 12 s? | [Python](labs/lab06.py) | [Jupyter](notebooks/notebook06.ipynb) |
| 07 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=36) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=39) | **Pole placement** · What happens to peak force when the poles move from −3 and −2 to −6 and −4? | [Python](labs/lab07.py) | [Jupyter](notebooks/notebook07.ipynb) |
| 08 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=40) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=44) | **Sampling and stability** · Why does the sampled stage behave differently at periods of 0.35 s and 0.45 s? | [Python](labs/lab08.py) | [Jupyter](notebooks/notebook08.ipynb) |
| 09 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=44) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=49) | **Velocity estimation** · How much does the Kalman filter reduce velocity RMSE relative to backward differences? | [Python](labs/lab09.py) | [Jupyter](notebooks/notebook09.ipynb) |
| 10 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=48) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=54) | **Local Lyapunov analysis** · At radius 1.5, what bound on the decay of the Lyapunov function follows from the matrix P? | [Python](labs/lab10.py) | [Jupyter](notebooks/notebook10.ipynb) |
| 11 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=53) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=59) | **Optimal feedback** · How close is the minimum cost on the gain grid to the Riccati solution? | [Python](labs/lab11.py) | [Jupyter](notebooks/notebook11.ipynb) |
| 12 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=58) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=64) | **Constrained MPC** · Starting at state 3, why are all four inputs in the first optimal plan equal to −1? | [Python](labs/lab12.py) | [Jupyter](notebooks/notebook12.ipynb) |
| 13 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=63) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=70) | **Digital thermal control** · At a sample period of 1 s, which gain makes the digital pole reach −1? | [Python](labs/lab13.py) | [Jupyter](notebooks/notebook13.ipynb) |
| 14 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=68) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=75) | **Frequency grids** · Does a delay of 0.45 s exceed the first critical delay calculated from the phase margin? | [Python](labs/lab14.py) | [Jupyter](notebooks/notebook14.ipynb) |
| 15 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=72) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=79) | **MPC with CVXPY** · Why is a four-step plan feasible from 3 but infeasible from 3.5? | [Python](labs/lab15.py) | [Jupyter](notebooks/notebook15.ipynb) |
| 16 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=77) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=84) | **System identification** · How does changing the probe amplitude from 0 to 0.3 affect the data rank and validation error? | [Python](labs/lab16.py) | [Jupyter](notebooks/notebook16.ipynb) |
| 17 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=81) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=88) | **Neural feedback** · How does limiting the correction’s Lipschitz bound to 0.35 change the local pole? | [Python](labs/lab17.py) | [Jupyter](notebooks/notebook17.ipynb) |
| 18 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=85) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=92) | **Policy iteration** · Starting at gain 0.3, how close is the learned gain to the LQR gain after six updates? | [Python](labs/lab18.py) | [Jupyter](notebooks/notebook18.ipynb) |
| 19 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=89) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=97) | **Switched systems** · How does increasing the off-diagonal entry from 0.4 to 0.8 change the two-step spectral radius? | [Python](labs/lab19.py) | [Jupyter](notebooks/notebook19.ipynb) |
| 20 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=93) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=101) | **Action filtering** · With disturbances bounded by 0.08, how does a contraction factor of 0.8 affect the final state magnitude? | [Python](labs/lab20.py) | [Jupyter](notebooks/notebook20.ipynb) |
| 21 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=98) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=106) | **Robot joint friction** · Why does applying the fitted friction compensation without a limit increase joint energy? | [Python](labs/lab21.py) | [Jupyter](notebooks/notebook21.ipynb) |
| 22 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=103) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=111) | **Factory dispatch** · What happens to the error norm when each dispatch mode is held for three periods? | [Python](labs/lab22.py) | [Jupyter](notebooks/notebook22.ipynb) |
| 23 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=108) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=116) | **Vehicle path tracking** · At 3 m per sample, how does a one-sample image delay change the spectral radius? | [Python](labs/lab23.py) | [Jupyter](notebooks/notebook23.ipynb) |
| 24 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=113) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=121) | **Humanoid balance** · With a reach of 0.30 m, why do initial offsets of 0.20 m and 0.21 m lead to different outcomes? | [Python](labs/lab24.py) | [Jupyter](notebooks/notebook24.ipynb) |
| 25 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=118) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=126) | **Supply chain replenishment** · How does using the fitted demand forecast instead of a zero forecast change order variance? | [Python](labs/lab25.py) | [Jupyter](notebooks/notebook25.ipynb) |
