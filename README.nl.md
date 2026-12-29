# Automatische regeltechniek

[English](README.md) · [Français](README.fr.md) · **Nederlands** · [Tiếng Việt](README.vi.md)

[**Kim Phuc Tran**](https://sites.google.com/view/kim-phuc-tran)  
*Automatic Control Theory. From feedback fundamentals to AI-enabled systems* · 2026

- **Engelstalige studenteneditie (251 pagina’s)** · [Online lezen](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf) · [Pdf downloaden](https://raw.githubusercontent.com/kimphuctran/automatic-control-theory/master/textbook/Automatic_Control_Theory_Student.pdf)
- **Vietnameestalige studenteneditie (259 pagina’s)** · [Online lezen](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf) · [Pdf downloaden](https://raw.githubusercontent.com/kimphuctran/automatic-control-theory/master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf)

[Naar de practica](https://kimphuctran.github.io/automatic-control-theory/?lang=nl) · [Stabiliteitssimulator](https://kimphuctran.github.io/automatic-control-theory/stability.html?lang=nl) · [Download de practica](https://kimphuctran.github.io/automatic-control-theory/Python_Labs.zip)

Voorspel de uitkomst, voer het experiment uit en verander één aanname. Maak in je verslag onderscheid tussen een bewijs, een numerieke controle en een waarneming.

## Robotregeling · 21 / 24

Uitbreiding van practica 21 en 24. Verander de bemonsteringstijd, last en koppellimiet van een robotarm. Onderzoek daarna of een humanoïde robot zijn evenwicht kan herstellen als elke stap 10 ms langer duurt. Vergelijk de lokale polen met een begrensde simulatie en bepaal de grens van het attractiegebied.

[**Industriële robotarm**](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=nl&case=arm) · [**Evenwicht van een humanoïde**](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=nl&case=humanoid)  
Lesmateriaal · [PDF EN](https://kimphuctran.github.io/automatic-control-theory/robotics/Control_EN.pdf) · [PDF VI](https://kimphuctran.github.io/automatic-control-theory/robotics/Control_VI.pdf) · [Python](robotics/robot_control.py) · [Colab](https://colab.research.google.com/github/kimphuctran/automatic-control-theory/blob/master/robotics/Robot_Control.ipynb) · [Jupyter](robotics/Robot_Control.ipynb)

## Onderwijs, totstandkoming en herziening van het boek

Van 2009 tot en met 2018 gaf ik de volgende vakken aan Phan Chau Trinh University (PCT) en Dong A University (UDA).

- Wiskunde voor ingenieurs
- Schakelingstheorie
- Automatische regeltechniek
- Industriële regelapparatuur
- Digitale signaalverwerking en telecommunicatie (inclusief informatietheorie)

**2009 · Eerste cursusnotities**

In 2009 schreef ik mijn eerste cursusnotities voor *Automatische regeltechniek*.

**2009–2012 · Onderwijs**

Ik gaf dit vak van 2009 tot en met 2012. Een vraag uit de klassieke regeltechniek loopt nog steeds door het boek. Hoe weten we of een systeem dat goed lijkt te reageren stabiel blijft wanneer de versterking, de belasting of de bemonsteringsperiode verandert?

**2014–2018 · Redactie en voltooiing**

Van 2014 tot en met augustus 2018 heb ik het kernmateriaal voor dit vak geredigeerd en voltooid.

**December 2026 · Eindredactie, gerichte actualisering en openbare uitgave**

In december 2026 heb ik de tekst herzien, enkele voorbeelden bijgewerkt en de Engelse en Vietnamese studentenversies gepubliceerd.

Beide edities tellen 40 hoofdstukken en 160 opgaven. Ze gebruiken dezelfde code en 40 Jupyter-notebooks.

Ik ontwikkelde de grondslagen van dit vak van 2009 tot en met augustus 2018 en publiceerde ze na kleine redactionele correcties. De nieuwe hoofdstukken breiden de cursus uit met ontwerpstudies en numerieke experimenten.

**31–35 · Digitale en voorspellende regeling**  
Z-transformatie en geheugen · Poolplaatsing met RST · Digitale PID en kwantisatie · Van minimale variantie naar MPC · Multivariabele MPC zonder statische fout

**36–40 · Fuzzyregeling, glijdemodi en robuustheid**  
Fuzzyregeling van Mamdani · Stabiliteit van Takagi–Sugeno-modellen · Glijdemoderegeling · Bemonsterde glijdemodus en super-twisting · Buisgebaseerde MPC en begrensde fouten

[Polen en vertraging](https://kimphuctran.github.io/automatic-control-theory/digital.html?lang=nl)


## Onderzoeksperspectief

De nieuwe onderzoekshoofdstukken en Pythonproeven komen voort uit mijn latere werk. Deel VI verbindt de grenzen van actuatoren, statistische procesbewaking en decentrale regeling met Human-Centered Learning Mechanics (HCLM). Een nieuw beleid vermindert het aantal fouten van 78 naar 45 maar veroorzaakt zes nieuwe fouten bij beperkt zicht. Wanneer is invoering verantwoord?

**De volgende terugkoppellus** · [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=234) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=241)

In het slotessay beschrijf ik hoe mijn werk over meetfouten en regelkaarten leidde tot onderzoek naar modelupdates die ingenieurs kunnen toetsen, begrenzen of stopzetten.

Onderzoeksprojecten  
[HCLM](https://github.com/kimphuctran/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE) · [Directional MPC](https://github.com/kimphuctran/directional-mpc) · [Digital actuation](https://github.com/kimphuctran/exact-digital-actuation-budgets) · [SPM](https://github.com/kimphuctran/budgeted-post-run-review) · [Witsenhausen](https://github.com/kimphuctran/witsenhausen-projected-proximal) · [TEX-KNOW](https://github.com/kimphuctran/TEX-KNOW) · [MIPST-KNOW](https://github.com/kimphuctran/MIPST-KNOW) · [Autonomy Frontier](https://github.com/kimphuctran/autonomy-frontier-theorem)

[Onderwijservaring](https://sites.google.com/view/kim-phuc-tran#h.4tq8yq7n190f) · [Alle 40 proeven uitvoeren](run_all.py)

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
| 01 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=10) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=10) | **Temperatuurregeling** · Hoeveel verschuift elke evenwichtstemperatuur als het warmteverlies met 4 W toeneemt? | [Python](labs/lab01.py) | [Jupyter](notebooks/notebook01.ipynb) |
| 02 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=14) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=14) | **Terugkoppeling** · Welk testsignaal onthult een verkeerd teken voor de meetruis in de uitgangsvergelijking? | [Python](labs/lab02.py) | [Jupyter](notebooks/notebook02.ipynb) |
| 03 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=19) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=19) | **Nulpunten en doorschot** · Hoe verandert de beginbeweging als het nulpunt van −4 naar +4 verschuift? | [Python](labs/lab03.py) | [Jupyter](notebooks/notebook03.ipynb) |
| 04 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=23) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=24) | **Wortellijn** · Hoeveel polen gaan naar het rechterhalfvlak als K van 5,9 naar 6,1 stijgt? | [Python](labs/lab04.py) | [Jupyter](notebooks/notebook04.ipynb) |
| 05 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=28) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=30) | **Nyquist en vertraging** · Bij welke vertraging verdwijnt de fasemarge op de frequentie waar de versterking 0 dB is? | [Python](labs/lab05.py) | [Jupyter](notebooks/notebook05.ipynb) |
| 06 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=33) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=35) | **Integratorverzadiging** · Waarom blijft de gewone PI-regelaar na de verlaging van de gewenste temperatuur op 12 s vol vermogen vragen? | [Python](labs/lab06.py) | [Jupyter](notebooks/notebook06.ipynb) |
| 07 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=39) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=41) | **Poolplaatsing** · Hoe verandert de piekkracht als de polen van −3 en −2 naar −6 en −4 verschuiven? | [Python](labs/lab07.py) | [Jupyter](notebooks/notebook07.ipynb) |
| 08 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=43) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=46) | **Bemonstering en stabiliteit** · Waarom gedraagt de slede zich anders bij bemonsteringsperioden van 0,35 s en 0,45 s? | [Python](labs/lab08.py) | [Jupyter](notebooks/notebook08.ipynb) |
| 09 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=48) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=51) | **Snelheidsschatting** · Hoeveel lager is de RMSE van de geschatte snelheid met het Kalmanfilter dan met achterwaartse verschillen? | [Python](labs/lab09.py) | [Jupyter](notebooks/notebook09.ipynb) |
| 10 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=53) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=56) | **Lokale Lyapunovanalyse** · Welke grens voor de afname van de Lyapunovfunctie volgt uit matrix P bij een straal van 1,5? | [Python](labs/lab10.py) | [Jupyter](notebooks/notebook10.ipynb) |
| 11 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=58) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=62) | **Optimale terugkoppeling** · Hoe dicht ligt de laagste kost op het rooster van versterkingen bij de Riccati-oplossing? | [Python](labs/lab11.py) | [Jupyter](notebooks/notebook11.ipynb) |
| 12 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=63) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=67) | **Voorspellende regeling met beperkingen** · Waarom zijn de vier ingangen van het eerste optimale plan allemaal −1 bij begintoestand 3? | [Python](labs/lab12.py) | [Jupyter](notebooks/notebook12.ipynb) |
| 13 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=69) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=74) | **Digitale temperatuurregeling** · Bij welke versterking bereikt de discrete pool −1 als de bemonsteringsperiode 1 s is? | [Python](labs/lab13.py) | [Jupyter](notebooks/notebook13.ipynb) |
| 14 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=74) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=79) | **Frequentieroosters** · Is 0,45 s langer dan de eerste kritieke vertraging die uit de fasemarge volgt? | [Python](labs/lab14.py) | [Jupyter](notebooks/notebook14.ipynb) |
| 15 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=78) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=83) | **MPC met CVXPY** · Waarom is een plan met vier stappen wel haalbaar vanuit toestand 3 maar niet vanuit 3,5? | [Python](labs/lab15.py) | [Jupyter](notebooks/notebook15.ipynb) |
| 16 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=83) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=88) | **Systeemidentificatie** · Hoe veranderen de rang van de datamatrix en de validatiefout als de amplitude van de excitatie van 0 naar 0,3 gaat? | [Python](labs/lab16.py) | [Jupyter](notebooks/notebook16.ipynb) |
| 17 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=87) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=92) | **Neurale terugkoppeling** · Hoe verandert de lokale pool als de Lipschitzconstante van de correctie hoogstens 0,35 mag zijn? | [Python](labs/lab17.py) | [Jupyter](notebooks/notebook17.ipynb) |
| 18 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=91) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=96) | **Beleidsiteratie** · Hoe dicht ligt de geleerde versterking na zes updates bij de LQR-versterking als de beginwaarde 0,3 is? | [Python](labs/lab18.py) | [Jupyter](notebooks/notebook18.ipynb) |
| 19 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=95) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=101) | **Geschakelde systemen** · Hoe verandert de spectrale straal van het tweestapsproduct als het element naast de diagonaal van 0,4 naar 0,8 stijgt? | [Python](labs/lab19.py) | [Jupyter](notebooks/notebook19.ipynb) |
| 20 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=100) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=106) | **Stuursignalen filteren** · Welke invloed heeft een contractiefactor van 0,8 op de absolute eindtoestand bij verstoringen met een grootte van hoogstens 0,08? | [Python](labs/lab20.py) | [Jupyter](notebooks/notebook20.ipynb) |
| 21 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=105) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=111) | **Wrijving in een robotgewricht** · Waarom neemt de energie van het gewricht toe als de geschatte wrijving zonder begrenzing wordt gecompenseerd? | [Python](labs/lab21.py) | [Jupyter](notebooks/notebook21.ipynb) |
| 22 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=110) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=116) | **Productieplanning** · Hoe verandert de foutnorm als elke planningsmodus drie perioden behouden blijft? | [Python](labs/lab22.py) | [Jupyter](notebooks/notebook22.ipynb) |
| 23 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=115) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=121) | **Trajectvolging van een voertuig** · Hoe verandert de spectrale straal bij 3 m per meetinterval als het camerabeeld één interval vertraagd is? | [Python](labs/lab23.py) | [Jupyter](notebooks/notebook23.ipynb) |
| 24 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=120) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=126) | **Evenwicht van een mensachtige robot** · Waarom leiden beginuitwijkingen van 0,20 m en 0,21 m bij een maximaal stapbereik van 0,30 m tot verschillende uitkomsten? | [Python](labs/lab24.py) | [Jupyter](notebooks/notebook24.ipynb) |
| 25 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=125) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=131) | **Voorraadaanvulling** · Hoe verandert de variantie van de bestellingen als het geschatte model de nulvoorspelling vervangt? | [Python](labs/lab25.py) | [Jupyter](notebooks/notebook25.ipynb) |
| 26 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=131) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=137) | **Drogen binnen de deadline** · Kan extra capaciteit van de sproeiklep helpen om de stof in vijf stappen te drogen? | [Python](labs/lab26.py) | [Jupyter](notebooks/notebook26.ipynb) |
| 27 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=138) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=144) | **Bewaking van een gesloten lus** · Hoe kunnen gelijke meetwaarden een temperatuurverschil van één kelvin verbergen? | [Python](labs/lab27.py) | [Jupyter](notebooks/notebook27.ipynb) |
| 28 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=145) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=151) | **Decentrale regeling** · Waarom zou een station een onderdeel verder van het doel plaatsen om het volgende station te helpen? | [Python](labs/lab28.py) | [Jupyter](notebooks/notebook28.ipynb) |
| 29 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=152) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=158) | **HCLM en stabiliteit** · Hoe kan een update het verlies verlagen en de vertraagde regelkring toch dichter bij instabiliteit brengen? | [Python](labs/lab29.py) | [Jupyter](notebooks/notebook29.ipynb) |
| 30 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=158) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=164) | **Bewijs voor autonomie** · Zou je een daling van 78 naar 45 fouten aanvaarden als er zes nieuwe fouten bij beperkt zicht ontstaan? | [Python](labs/lab30.py) | [Jupyter](notebooks/notebook30.ipynb) |
| 31 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=165) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=172) | **Z-transformatie en geheugen** · Waarom kan de gefilterde meting één bemonsteringsstap na een puls pieken? | [Python](labs/lab31.py) | [Jupyter](notebooks/notebook31.ipynb) |
| 32 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=173) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=180) | **Poolplaatsing met RST** · Wat gebeurt er met de gekozen polen als de processor één stap vertraging toevoegt? | [Python](labs/lab32.py) | [Jupyter](notebooks/notebook32.ipynb) |
| 33 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=181) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=188) | **Digitale PID en kwantisatie** · Waarom blijft de uitgang op 0,40 staan als de aandrijving ook 0,45 toelaat? | [Python](labs/lab33.py) | [Jupyter](notebooks/notebook33.ipynb) |
| 34 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=187) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=194) | **Van minimale variantie naar MPC** · Hoe verandert een grens op de stuurvariatie de eerste twee beslissingen? | [Python](labs/lab34.py) | [Jupyter](notebooks/notebook34.ipynb) |
| 35 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=194) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=201) | **Multivariabele MPC zonder statische fout** · Hoe verdwijnt de blijvende fout als twee lussen actuatoren delen? | [Python](labs/lab35.py) | [Jupyter](notebooks/notebook35.ipynb) |
| 36 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=201) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=208) | **Fuzzyregeling van Mamdani** · Hoe beïnvloeden overlappende regels en defuzzificatie het stuursignaal rond het evenwicht? | [Python](labs/lab36.py) | [Jupyter](notebooks/notebook36.ipynb) |
| 37 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=208) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=215) | **Stabiliteit van Takagi–Sugeno-modellen** · Welke kruistermen moet een gemeenschappelijke Lyapunovfunctie afdekken bij twee gemengde regels? | [Python](labs/lab37.py) | [Jupyter](notebooks/notebook37.ipynb) |
| 38 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=214) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=221) | **Glijdemoderegeling** · Welke storingsgrens garandeert dat de positioneertafel het glijvlak bereikt? | [Python](labs/lab38.py) | [Jupyter](notebooks/notebook38.ipynb) |
| 39 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=221) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=228) | **Bemonsterde glijdemodus en super-twisting** · Welke garantie blijft gelden als de ingang tussen metingen constant is? | [Python](labs/lab39.py) | [Jupyter](notebooks/notebook39.ipynb) |
| 40 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=228) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=235) | **Buisgebaseerde MPC en begrensde fouten** · Vergelijk PI, fuzzyregeling, glijdemodus en tube-MPC op dezelfde aandrijving met 41 niveaus. Welke grenzen kunt u bewijzen? | [Python](labs/lab40.py) | [Jupyter](notebooks/notebook40.ipynb) |
