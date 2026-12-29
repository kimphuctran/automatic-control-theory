# Robot control · Automatic Control Theory

Kim Phuc Tran · 2026

[English](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=en) · [Français](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=fr) · [Nederlands](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=nl) · [Tiếng Việt](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=vi)

## Robot control

Extend Labs 21 and 24. Change the sample period, payload and torque limit of a pick-and-place arm. Then test whether a humanoid can recover when every step takes 10 ms longer. Compare a local pole test with constrained simulation and identify the boundary of the recovery region.

[Industrial arm](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=en&case=arm) · [Humanoid balance](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=en&case=humanoid) · [Lecture notes EN](Control_EN.pdf) · [Lecture notes VI](Control_VI.pdf)

Simulated systems for teaching. No hardware commands.

## Commande des robots

Prolongement des TP 21 et 24. Modifiez la période, la charge et la limite de couple d’un bras de manutention. Testez ensuite la récupération de l’équilibre lorsque chaque pas dure 10 ms de plus. Comparez les pôles locaux à la simulation avec saturation et déterminez la frontière du bassin d’attraction.

[Bras industriel](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=fr&case=arm) · [Équilibre humanoïde](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=fr&case=humanoid) · [Cours EN](Control_EN.pdf) · [Cours VI](Control_VI.pdf)

Simulations pédagogiques sans commande de matériel.

## Robotregeling

Uitbreiding van practica 21 en 24. Verander de bemonsteringstijd, last en koppellimiet van een robotarm. Onderzoek daarna of een humanoïde robot zijn evenwicht kan herstellen als elke stap 10 ms langer duurt. Vergelijk de lokale polen met een begrensde simulatie en bepaal de grens van het attractiegebied.

[Industriële robotarm](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=nl&case=arm) · [Evenwicht van een humanoïde](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=nl&case=humanoid) · [Lesmateriaal EN](Control_EN.pdf) · [Lesmateriaal VI](Control_VI.pdf)

Onderwijssimulaties zonder aansturing van hardware.

## Điều khiển robot

Mở rộng bài 21 và 24. Thay đổi chu kỳ lấy mẫu, tải và giới hạn mômen của cánh tay gắp đặt. Sau đó kiểm tra khả năng lấy lại thăng bằng của robot hình người khi mỗi bước kéo dài thêm 10 ms. So sánh cực cục bộ với mô phỏng có bão hòa và tìm biên miền hút.

[Robot công nghiệp](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=vi&case=arm) · [Thăng bằng robot hình người](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=vi&case=humanoid) · [Bài giảng EN](Control_EN.pdf) · [Bài giảng VI](Control_VI.pdf)

Chỉ dùng cho mô phỏng học tập, không điều khiển thiết bị thật.

## Reproduce the experiments

Use Python 3 with NumPy and SciPy. Run these commands from this directory. The [notebook](Robot_Control.ipynb) also uses Matplotlib. It runs in [Colab](https://colab.research.google.com/github/kimphuctran/automatic-control-theory/blob/master/robotics/Robot_Control.ipynb).

~~~sh
python -m pip install numpy scipy matplotlib
python robot_control.py
python -m unittest -v test_robot_control
~~~

The browser sliders and CSV export work offline from index.html. The links to Colab, course pages and references require the internet.

For Lab 21 the fitted coefficient is retained but the plant inertia and PD gains change. The local linear pole radius at 40 ms with 0.5 kg and compensation 2.6 rises from 0.87799 to 1.10757 with one extra sample of delay. The clipped simulation is a separate finite run.

For Lab 24 use the divergent offset relative to the stance foot. At 0.20 m the nominal basin radius is 0.205535 m. Repeating a 10 ms delay reduces it to 0.195502 m. A one-time delay and a persistent delay have different maps. The notebook tests both.

The end of the plot at |z| > 0.45 m is a display cutoff. The basin calculation decides recovery under the chosen model.

## Course connections

[Lab 21](../labs/lab21.py) · [Lab 24](../labs/lab24.py) · [Course website](https://kimphuctran.github.io/automatic-control-theory/?lang=en)
