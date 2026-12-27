# Automatische regeltechniek

[English](README.md) · [Français](README.fr.md) · **Nederlands** · [Tiếng Việt](README.vi.md)

**Kim Phuc Tran** · [ENSAIT, Université de Lille](https://sites.google.com/view/kim-phuc-tran)  
*Automatic Control Theory. From feedback fundamentals to AI-enabled systems* · 2026

- **Engelstalige studenteneditie (177 pagina’s)** · [Online lezen](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf) · [Pdf downloaden](https://github.com/kimphuctran/automatic-control-theory/raw/refs/heads/master/textbook/Automatic_Control_Theory_Student.pdf)
- **Vietnameestalige studenteneditie (185 pagina’s)** · [Online lezen](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf) · [Pdf downloaden](https://github.com/kimphuctran/automatic-control-theory/raw/refs/heads/master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf)

[Naar de practica](https://kimphuctran.github.io/automatic-control-theory/?lang=nl) · [Stabiliteitssimulator](https://kimphuctran.github.io/automatic-control-theory/stability.html?lang=nl) · [Download de practica](https://kimphuctran.github.io/automatic-control-theory/Python_Labs.zip)

Voorspel de uitkomst, voer het experiment uit en verander één aanname. Maak in je verslag onderscheid tussen een bewijs, een numerieke controle en een waarneming.

## Onderwijs, totstandkoming en herziening van het boek

Deze colleges maakten deel uit van het onderwijs dat ik van 2009 tot en met augustus 2018 ontwikkelde. Na mijn colleges over regeltechniek en industriële automatisering in Vietnam gaf ik les in Python en machine learning aan de Université Bretagne Sud. In september 2018 trad ik in dienst bij ENSAIT. [Onderwijsoverzicht, §1.2.1 (PDF)](https://lilloa.univ-lille.fr/bitstream/handle/20.500.12210/74884/HDR_TRAN_Kim-Phuc.pdf#page=22)

**2009 · Eerste cursusnotities**

In 2009 schreef ik mijn eerste cursusnotities voor *Lý thuyết điều khiển tự động* (Automatische regeltechniek). Ik was toen docent aan de Phan Chau Trinh-universiteit in de provincie Quang Nam in Vietnam.

**2009–2012 · Onderwijs**

Ik gaf dit vak van 2009 tot en met 2012. Een vraag uit de klassieke regeltechniek loopt nog steeds door het boek. Hoe weten we of een systeem dat goed lijkt te reageren stabiel blijft wanneer de versterking, de belasting of de bemonsteringsperiode verandert?

**2014–2018 · Redactie en voltooiing**

Tussen 2014 en 2018 heb ik het kernmateriaal voor dit vak geredigeerd en voltooid.

**2018–2024 · Van regeltechniek naar wetenschappelijk rekenen**

In 2018 ging ik aan de slag bij ENSAIT aan de Université de Lille. In de ingenieursopleiding gebruiken studenten Python en machinaal leren om beslissingen over productie en voorraden te nemen. In Lille geef ik sinds 2023 *Machine Learning with Python* aan de doctoraatsschool MADIS en sinds 2024 *Using Python for Research* aan ENGSYS.

**December 2026 · Eindredactie, gerichte actualisering en openbare uitgave**

In december 2026 heb ik de eindredactie verzorgd, enkele voorbeelden bijgewerkt op basis van de huidige kennis en de twee studentenedities openbaar gemaakt. De Pythonexperimenten, AI-toepassingen en onderzoekshoofdstukken over HCLM horen bij deze editie.

Beide edities tellen 30 hoofdstukken en 120 opgaven. Ze gebruiken dezelfde code en 30 Jupyter-notebooks.

## Onderzoeksperspectief

De nieuwe onderzoekshoofdstukken en Pythonproeven komen voort uit mijn latere werk. Deel VI verbindt de grenzen van actuatoren, statistische procesbewaking en decentrale regeling met Human-Centered Learning Mechanics (HCLM). Een nieuw beleid vermindert het aantal fouten van 78 naar 45 maar veroorzaakt zes nieuwe fouten bij beperkt zicht. Wanneer is invoering verantwoord?

**De volgende terugkoppellus** · [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=162) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=169)

In het slotessay beschrijf ik hoe mijn werk over meetfouten en regelkaarten leidde tot onderzoek naar modelupdates die ingenieurs kunnen toetsen, begrenzen of stopzetten.

Onderzoeksprojecten  
[HCLM](https://github.com/kimphuctran/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE) · [Directional MPC](https://github.com/kimphuctran/directional-mpc) · [Digital actuation](https://github.com/kimphuctran/exact-digital-actuation-budgets) · [SPM](https://github.com/kimphuctran/budgeted-post-run-review) · [Witsenhausen](https://github.com/kimphuctran/witsenhausen-projected-proximal) · [TEX-KNOW](https://github.com/kimphuctran/TEX-KNOW) · [MIPST-KNOW](https://github.com/kimphuctran/MIPST-KNOW) · [Autonomy Frontier](https://github.com/kimphuctran/autonomy-frontier-theorem)

[Onderwijservaring](https://sites.google.com/view/kim-phuc-tran#h.4tq8yq7n190f) · [Alle 30 proeven uitvoeren](run_all.py)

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

| # | PDF | Vraag | Code | Notebook |
|---|---|---|---|---|
| 01 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=8) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=8) | **Temperatuurregeling** · Hoeveel verschuift elke evenwichtstemperatuur als het warmteverlies met 4 W toeneemt? | [Python](labs/lab01.py) | [Jupyter](notebooks/notebook01.ipynb) |
| 02 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=12) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=13) | **Terugkoppeling** · Welk testsignaal onthult een verkeerd teken voor de meetruis in de uitgangsvergelijking? | [Python](labs/lab02.py) | [Jupyter](notebooks/notebook02.ipynb) |
| 03 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=17) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=18) | **Nulpunten en doorschot** · Hoe verandert de beginbeweging als het nulpunt van −4 naar +4 verschuift? | [Python](labs/lab03.py) | [Jupyter](notebooks/notebook03.ipynb) |
| 04 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=21) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=23) | **Wortellijn** · Hoeveel polen gaan naar het rechterhalfvlak als K van 5,9 naar 6,1 stijgt? | [Python](labs/lab04.py) | [Jupyter](notebooks/notebook04.ipynb) |
| 05 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=26) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=29) | **Nyquist en vertraging** · Bij welke vertraging verdwijnt de fasemarge op de frequentie waar de versterking 0 dB is? | [Python](labs/lab05.py) | [Jupyter](notebooks/notebook05.ipynb) |
| 06 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=31) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=34) | **Integratorverzadiging** · Waarom blijft de gewone PI-regelaar na de verlaging van de gewenste temperatuur op 12 s vol vermogen vragen? | [Python](labs/lab06.py) | [Jupyter](notebooks/notebook06.ipynb) |
| 07 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=37) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=40) | **Poolplaatsing** · Hoe verandert de piekkracht als de polen van −3 en −2 naar −6 en −4 verschuiven? | [Python](labs/lab07.py) | [Jupyter](notebooks/notebook07.ipynb) |
| 08 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=41) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=45) | **Bemonstering en stabiliteit** · Waarom gedraagt de slede zich anders bij bemonsteringsperioden van 0,35 s en 0,45 s? | [Python](labs/lab08.py) | [Jupyter](notebooks/notebook08.ipynb) |
| 09 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=46) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=50) | **Snelheidsschatting** · Hoeveel lager is de RMSE van de geschatte snelheid met het Kalmanfilter dan met achterwaartse verschillen? | [Python](labs/lab09.py) | [Jupyter](notebooks/notebook09.ipynb) |
| 10 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=50) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=55) | **Lokale Lyapunovanalyse** · Welke grens voor de afname van de Lyapunovfunctie volgt uit matrix P bij een straal van 1,5? | [Python](labs/lab10.py) | [Jupyter](notebooks/notebook10.ipynb) |
| 11 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=55) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=61) | **Optimale terugkoppeling** · Hoe dicht ligt de laagste kost op het rooster van versterkingen bij de Riccati-oplossing? | [Python](labs/lab11.py) | [Jupyter](notebooks/notebook11.ipynb) |
| 12 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=60) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=66) | **Voorspellende regeling met beperkingen** · Waarom zijn de vier ingangen van het eerste optimale plan allemaal −1 bij begintoestand 3? | [Python](labs/lab12.py) | [Jupyter](notebooks/notebook12.ipynb) |
| 13 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=66) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=72) | **Digitale temperatuurregeling** · Bij welke versterking bereikt de discrete pool −1 als de bemonsteringsperiode 1 s is? | [Python](labs/lab13.py) | [Jupyter](notebooks/notebook13.ipynb) |
| 14 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=71) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=77) | **Frequentieroosters** · Is 0,45 s langer dan de eerste kritieke vertraging die uit de fasemarge volgt? | [Python](labs/lab14.py) | [Jupyter](notebooks/notebook14.ipynb) |
| 15 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=75) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=81) | **MPC met CVXPY** · Waarom is een plan met vier stappen wel haalbaar vanuit toestand 3 maar niet vanuit 3,5? | [Python](labs/lab15.py) | [Jupyter](notebooks/notebook15.ipynb) |
| 16 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=80) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=86) | **Systeemidentificatie** · Hoe veranderen de rang van de datamatrix en de validatiefout als de amplitude van de excitatie van 0 naar 0,3 gaat? | [Python](labs/lab16.py) | [Jupyter](notebooks/notebook16.ipynb) |
| 17 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=84) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=90) | **Neurale terugkoppeling** · Hoe verandert de lokale pool als de Lipschitzconstante van de correctie hoogstens 0,35 mag zijn? | [Python](labs/lab17.py) | [Jupyter](notebooks/notebook17.ipynb) |
| 18 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=88) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=94) | **Beleidsiteratie** · Hoe dicht ligt de geleerde versterking na zes updates bij de LQR-versterking als de beginwaarde 0,3 is? | [Python](labs/lab18.py) | [Jupyter](notebooks/notebook18.ipynb) |
| 19 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=92) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=99) | **Geschakelde systemen** · Hoe verandert de spectrale straal van het tweestapsproduct als het element naast de diagonaal van 0,4 naar 0,8 stijgt? | [Python](labs/lab19.py) | [Jupyter](notebooks/notebook19.ipynb) |
| 20 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=97) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=104) | **Stuursignalen filteren** · Welke invloed heeft een contractiefactor van 0,8 op de absolute eindtoestand bij verstoringen met een grootte van hoogstens 0,08? | [Python](labs/lab20.py) | [Jupyter](notebooks/notebook20.ipynb) |
| 21 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=102) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=109) | **Wrijving in een robotgewricht** · Waarom neemt de energie van het gewricht toe als de geschatte wrijving zonder begrenzing wordt gecompenseerd? | [Python](labs/lab21.py) | [Jupyter](notebooks/notebook21.ipynb) |
| 22 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=107) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=114) | **Productieplanning** · Hoe verandert de foutnorm als elke planningsmodus drie perioden behouden blijft? | [Python](labs/lab22.py) | [Jupyter](notebooks/notebook22.ipynb) |
| 23 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=112) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=119) | **Trajectvolging van een voertuig** · Hoe verandert de spectrale straal bij 3 m per meetinterval als het camerabeeld één interval vertraagd is? | [Python](labs/lab23.py) | [Jupyter](notebooks/notebook23.ipynb) |
| 24 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=117) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=124) | **Evenwicht van een mensachtige robot** · Waarom leiden beginuitwijkingen van 0,20 m en 0,21 m bij een maximaal stapbereik van 0,30 m tot verschillende uitkomsten? | [Python](labs/lab24.py) | [Jupyter](notebooks/notebook24.ipynb) |
| 25 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=122) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=129) | **Voorraadaanvulling** · Hoe verandert de variantie van de bestellingen als het geschatte model de nulvoorspelling vervangt? | [Python](labs/lab25.py) | [Jupyter](notebooks/notebook25.ipynb) |
| 26 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=128) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=135) | **Drogen binnen de deadline** · Kan extra capaciteit van de sproeiklep helpen om de stof in vijf stappen te drogen? | [Python](labs/lab26.py) | [Jupyter](notebooks/notebook26.ipynb) |
| 27 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=135) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=142) | **Bewaking van een gesloten lus** · Hoe kunnen gelijke meetwaarden een temperatuurverschil van één kelvin verbergen? | [Python](labs/lab27.py) | [Jupyter](notebooks/notebook27.ipynb) |
| 28 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=142) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=149) | **Decentrale regeling** · Waarom zou een station een onderdeel verder van het doel plaatsen om het volgende station te helpen? | [Python](labs/lab28.py) | [Jupyter](notebooks/notebook28.ipynb) |
| 29 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=149) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=156) | **HCLM en stabiliteit** · Hoe kan een update het verlies verlagen en de vertraagde regelkring toch dichter bij instabiliteit brengen? | [Python](labs/lab29.py) | [Jupyter](notebooks/notebook29.ipynb) |
| 30 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=155) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=162) | **Bewijs voor autonomie** · Zou je een daling van 78 naar 45 fouten aanvaarden als er zes nieuwe fouten bij beperkt zicht ontstaan? | [Python](labs/lab30.py) | [Jupyter](notebooks/notebook30.ipynb) |
