# Automatische regeltechniek

[English](README.md) · [Français](README.fr.md) · **Nederlands** · [Tiếng Việt](README.vi.md)

**Kim Phuc Tran** · [ENSAIT, Université de Lille](https://sites.google.com/view/kim-phuc-tran)  
*Automatic Control Theory. From feedback fundamentals to AI-enabled systems* · 2026

**[Lees het studieboek (PDF)](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf)** · [GitHub](https://github.com/kimphuctran/automatic-control-theory/blob/master/textbook/Automatic_Control_Theory_Student.pdf)  
Engelstalige studenteneditie · 133 pagina’s · 25 hoofdstukken · 100 oefeningen

[Naar de practica](https://kimphuctran.github.io/automatic-control-theory/?lang=nl) · [Stabiliteitssimulator](https://kimphuctran.github.io/automatic-control-theory/stability.html?lang=nl) · [Download de practica](https://kimphuctran.github.io/automatic-control-theory/Python_Labs.zip)

Voorspel de uitkomst, voer het experiment uit en verander één aanname. Maak in je verslag onderscheid tussen een bewijs, een numerieke controle en een waarneming.

## Onderwijs, totstandkoming en herziening van het boek

**2009 · Eerste cursusnotities**

In 2009 schreef ik mijn eerste cursusnotities voor *Lý thuyết điều khiển tự động* (Automatische regeltechniek). Ik was toen docent aan de Phan Chau Trinh-universiteit in de provincie Quang Nam in Vietnam.

**2009–2012 · Onderwijs**

Ik gaf dit vak van 2009 tot en met 2012. Een vraag uit de klassieke regeltechniek loopt nog steeds door het boek. Hoe weten we of een systeem dat goed lijkt te reageren stabiel blijft wanneer de versterking, de belasting of de bemonsteringsperiode verandert?

**2018–2024 · Van regeltechniek naar wetenschappelijk rekenen**

In 2018 ging ik aan de slag bij ENSAIT aan de Université de Lille. In de ingenieursopleiding gebruiken studenten Python en machinaal leren om beslissingen over productie en voorraden te nemen. In Lille geef ik sinds 2023 *Machine Learning with Python* aan de doctoraatsschool MADIS en sinds 2024 *Using Python for Research* aan ENGSYS.

**December 2026 · Herziening en uitbreiding van het Engelse manuscript**

Het Engelstalige boek werkt de cursus uit in 25 hoofdstukken. Het behandelt ook optimale regeling, regeling met beperkingen, Python-experimenten, machinaal leren en versterkend leren. Studenten onderzoeken de stabiliteit van elke nieuwe regelwet. De laatste vijf hoofdstukken gaan over industriële robots, slimme fabrieken, autonome voertuigen, het evenwicht van humanoïde robots en toeleveringsketens.

Bij de redactie zijn de notatie, rekenvoorbeelden en oefeningen op elkaar afgestemd. Elk hoofdstuk heeft een Python-script en een Jupyter-notebook. De practicumhandleidingen zijn beschikbaar in het Engels, Frans, Nederlands en Vietnamees.

[Onderwijservaring](https://sites.google.com/view/kim-phuc-tran#h.4tq8yq7n190f) · [Controle van de 25 scripts](https://github.com/kimphuctran/automatic-control-theory/actions/runs/51967839929)

## Experimenten met Python

Gebruik Python 3.12. Pak het archief uit en open een terminal in de map met het bestand requirements.txt. Maak een virtuele omgeving aan en activeer die. Voer de volgende opdrachten uit.

~~~sh
python -m pip install -r requirements.txt
python labs/lab01.py
python run_all.py
~~~

Elk script slaat een pdf op in de map figures. Installeer en start JupyterLab met de laatste twee opdrachten in dezelfde omgeving om de notebooks te openen. De gegevens zijn gesimuleerd. De programma’s sturen geen echte actuatoren aan.

~~~sh
python -m pip install jupyterlab
python -m jupyterlab
~~~

| # | Vraag | Code | Notebook |
|---|---|---|---|
| [01](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=8) | **Temperatuurregeling** · Hoeveel verschuift elke evenwichtstemperatuur als het warmteverlies met 4 W toeneemt? | [Python](labs/lab01.py) | [Jupyter](notebooks/notebook01.ipynb) |
| [02](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=12) | **Terugkoppeling** · Welk testsignaal onthult een verkeerd teken voor de meetruis in de uitgangsvergelijking? | [Python](labs/lab02.py) | [Jupyter](notebooks/notebook02.ipynb) |
| [03](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=17) | **Nulpunten en doorschot** · Hoe verandert de beginbeweging als het nulpunt van −4 naar +4 verschuift? | [Python](labs/lab03.py) | [Jupyter](notebooks/notebook03.ipynb) |
| [04](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=21) | **Wortellijn** · Hoeveel polen gaan naar het rechterhalfvlak als K van 5,9 naar 6,1 stijgt? | [Python](labs/lab04.py) | [Jupyter](notebooks/notebook04.ipynb) |
| [05](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=25) | **Nyquist en vertraging** · Bij welke vertraging verdwijnt de fasemarge op de frequentie waar de versterking 0 dB is? | [Python](labs/lab05.py) | [Jupyter](notebooks/notebook05.ipynb) |
| [06](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=30) | **Integratorverzadiging** · Waarom blijft de gewone PI-regelaar na de verlaging van de gewenste temperatuur op 12 s vol vermogen vragen? | [Python](labs/lab06.py) | [Jupyter](notebooks/notebook06.ipynb) |
| [07](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=36) | **Poolplaatsing** · Hoe verandert de piekkracht als de polen van −3 en −2 naar −6 en −4 verschuiven? | [Python](labs/lab07.py) | [Jupyter](notebooks/notebook07.ipynb) |
| [08](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=40) | **Bemonstering en stabiliteit** · Waarom gedraagt de slede zich anders bij bemonsteringsperioden van 0,35 s en 0,45 s? | [Python](labs/lab08.py) | [Jupyter](notebooks/notebook08.ipynb) |
| [09](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=44) | **Snelheidsschatting** · Hoeveel lager is de RMSE van de geschatte snelheid met het Kalmanfilter dan met achterwaartse verschillen? | [Python](labs/lab09.py) | [Jupyter](notebooks/notebook09.ipynb) |
| [10](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=48) | **Lokale Lyapunovanalyse** · Welke grens voor de afname van de Lyapunovfunctie volgt uit matrix P bij een straal van 1,5? | [Python](labs/lab10.py) | [Jupyter](notebooks/notebook10.ipynb) |
| [11](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=53) | **Optimale terugkoppeling** · Hoe dicht ligt de laagste kost op het rooster van versterkingen bij de Riccati-oplossing? | [Python](labs/lab11.py) | [Jupyter](notebooks/notebook11.ipynb) |
| [12](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=58) | **Voorspellende regeling met beperkingen** · Waarom zijn de vier ingangen van het eerste optimale plan allemaal −1 bij begintoestand 3? | [Python](labs/lab12.py) | [Jupyter](notebooks/notebook12.ipynb) |
| [13](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=63) | **Digitale temperatuurregeling** · Bij welke versterking bereikt de discrete pool −1 als de bemonsteringsperiode 1 s is? | [Python](labs/lab13.py) | [Jupyter](notebooks/notebook13.ipynb) |
| [14](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=68) | **Frequentieroosters** · Is 0,45 s langer dan de eerste kritieke vertraging die uit de fasemarge volgt? | [Python](labs/lab14.py) | [Jupyter](notebooks/notebook14.ipynb) |
| [15](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=72) | **MPC met CVXPY** · Waarom is een plan met vier stappen wel haalbaar vanuit toestand 3 maar niet vanuit 3,5? | [Python](labs/lab15.py) | [Jupyter](notebooks/notebook15.ipynb) |
| [16](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=77) | **Systeemidentificatie** · Hoe veranderen de rang van de datamatrix en de validatiefout als de amplitude van de excitatie van 0 naar 0,3 gaat? | [Python](labs/lab16.py) | [Jupyter](notebooks/notebook16.ipynb) |
| [17](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=81) | **Neurale terugkoppeling** · Hoe verandert de lokale pool als de Lipschitzconstante van de correctie hoogstens 0,35 mag zijn? | [Python](labs/lab17.py) | [Jupyter](notebooks/notebook17.ipynb) |
| [18](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=85) | **Beleidsiteratie** · Hoe dicht ligt de geleerde versterking na zes updates bij de LQR-versterking als de beginwaarde 0,3 is? | [Python](labs/lab18.py) | [Jupyter](notebooks/notebook18.ipynb) |
| [19](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=89) | **Geschakelde systemen** · Hoe verandert de spectrale straal van het tweestapsproduct als het element naast de diagonaal van 0,4 naar 0,8 stijgt? | [Python](labs/lab19.py) | [Jupyter](notebooks/notebook19.ipynb) |
| [20](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=93) | **Stuursignalen filteren** · Welke invloed heeft een contractiefactor van 0,8 op de absolute eindtoestand bij verstoringen met een grootte van hoogstens 0,08? | [Python](labs/lab20.py) | [Jupyter](notebooks/notebook20.ipynb) |
| [21](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=98) | **Wrijving in een robotgewricht** · Waarom neemt de energie van het gewricht toe als de geschatte wrijving zonder begrenzing wordt gecompenseerd? | [Python](labs/lab21.py) | [Jupyter](notebooks/notebook21.ipynb) |
| [22](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=103) | **Productieplanning** · Hoe verandert de foutnorm als elke planningsmodus drie perioden behouden blijft? | [Python](labs/lab22.py) | [Jupyter](notebooks/notebook22.ipynb) |
| [23](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=108) | **Trajectvolging van een voertuig** · Hoe verandert de spectrale straal bij 3 m per meetinterval als het camerabeeld één interval vertraagd is? | [Python](labs/lab23.py) | [Jupyter](notebooks/notebook23.ipynb) |
| [24](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=113) | **Evenwicht van een mensachtige robot** · Waarom leiden beginuitwijkingen van 0,20 m en 0,21 m bij een maximaal stapbereik van 0,30 m tot verschillende uitkomsten? | [Python](labs/lab24.py) | [Jupyter](notebooks/notebook24.ipynb) |
| [25](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=118) | **Voorraadaanvulling** · Hoe verandert de variantie van de bestellingen als het geschatte model de nulvoorspelling vervangt? | [Python](labs/lab25.py) | [Jupyter](notebooks/notebook25.ipynb) |
