# Algajate juhend: Dog Care Adventure mängu muutmine

**Tere tulemast!** See juhend õpetab, kuidas Dog Care Adventure mängu muuta. Sa õpid lisama uusi hooneid, looma uusi tegevusi ja kohandama mängu seadeid.

---

## Sisukord

1. [Ohutusjuhised - Kus MITTE muudatusi teha](#ohutusjuhised---kus-mitte-muudatusi-teha)
2. [Uue hoone lisamine](#2-uue-hoone-lisamine)
3. [Uue tegevuse lisamine hoonesse](#3-uue-tegevuse-lisamine-hoonesse)
4. [Mängu seadete muutmine](#4-mängu-seadete-muutmine)

---

## Ohutusjuhised - Kus MITTE muudatusi teha

**TÄHTIS:** Mõned failid kontrollivad mängu põhisüsteemi ja neid ei tohiks muuta, kui sa pole väga kogenud. Vead nendes failides võivad kogu mängu katki teha!

### 🚫 KEELATUD TSOONID (Ära puutu neid!)

Need failid kontrollivad olulisi mängusüsteeme. **ÄRA MUUDA NEID:**

#### 1. `main.py` - Mängu käivitamisfail
- See fail käivitab mängu ja ühendab Pygame Zero'ga
- **Miks mitte puutuda:** Kui selle katki teed, ei käivitu mäng üldse
- **Millal võid puutuda:** Mitte kunagi, välja arvatud kui isa aitab

#### 2. `engine/` kaust - Põhimängusüsteemid
Enamikku faile siin kaustas ei tohiks muuta:

- **`engine/player.py`** - Kontrollib mängija liikumist
  - **Miks mitte puutuda:** Liikumine on keeruline! Kui selle katki teed, ei saa mängija liikuda või kõnnib läbi seinte

- **`engine/world.py`** - Kontrollib kaarti/ruudustikusüsteemi
  - **Miks mitte puutuda:** See haldab kogu mängumaailma. Üks viga ja midagi ei kuvata õigesti

- **`engine/game.py`** - Peamine mängukontroller
  - **Erijuht:** Sa VÕID muuta KAHTE konkreetset osa:
    - ✓ Importe faili alguses (hoonete lisamisel)
    - ✓ `_setup_buildings()` meetodit (umbes 58. real)
    - ✗ Kõik muu on keelatud!

#### 3. `entities/` kaust - Mänguobjektid
Need määravad, kuidas asjad seesmiselt töötavad:

- **`entities/building.py`** - Baashoone klass
  - **Miks mitte puutuda:** Kõik sinu hooned pärivad sellest. Kui selle katki teed, lähevad KÕIK hooned katki
  - **On OK seda faili LUGEDA**, et mõista, kuidas hooned töötavad

- **`entities/stat.py`** - Statistikasüsteem (nälg/õnn)
  - **Miks mitte puutuda:** See kontrollib, kuidas statistika aja jooksul väheneb. See on keeruline matemaatika!

#### 4. `ui/` kaust - Kasutajaliidese süsteemid
Need kontrollivad menüüsid ja kuvamist:

- **`ui/menu.py`** - Menüüsüsteem
  - **Miks mitte puutuda:** See paneb kõik menüüd töötama. Sa KASUTAD seda oma hoonetes, aga ära muuda seda

- **`ui/hud.py`** - Ekraaniinfo (statistika ekraani ülaosas)
  - **Miks mitte puutuda:** See joonistab kõik ribad ja numbrid ekraani ülaosas

### ✅ OHUTUD TSOONID (Siin võid töötada!)

Need on kohad, kus sa PEAKSID muudatusi tegema:

#### 1. `config/settings.py` - Mängu seaded
- **100% ohutu!** See ON LOODUD muutmiseks
- Muuda mis tahes numbrit
- Kui midagi ära rikkud, lihtsalt võta tagasi või lähtesta numbrid
- **Halvim juhtum:** Mäng on liiga lihtne/raske, aga miski ei lähe katki

#### 2. `locations/` kaust - Kõik hoonemängud
- **Ohutu luua uusi faile!** Kopeeri mall ja tee, mida tahad
- **Ohutu muuta olemasolevaid hooneid!** Lisa uusi tegevusi, muuda menüüsid
- **Halvim juhtum:** Üks hoone on katki, aga ülejäänud mäng töötab

#### 3. `location_template.py`
- **Ohutu kopeerida ja muuta!** Selleks see ongi
- Ära kustuta algset malli (vajad seda tulevaste hoonete jaoks)

### 🟨 PIIRATUD JUURDEPÄÄSUGA TSOONID (Ole ettevaatlik)

Need failid vajavad väikeseid muudatusi hoonete lisamisel, aga ole hoolikas:

#### 1. `locations/__init__.py`
- **Mida muuta:** Ainult lisa impordiread ja uuenda `__all__` nimekirja
- **Ole ettevaatlik:** Üks trükiviga siin ja ükski sinu hoonetest ei laadi
- **Nipp:** Järgi täpselt olemasolevat mustrit

#### 2. `engine/game.py`
- **Mida muuta:** Ainult importe (10. real) ja `_setup_buildings()` meetodit (58. real)
- **Ole ettevaatlik:** Ära kogemata kustuta ega muuda midagi muud selles failis
- **Nipp:** Lihtsalt lisa oma hoone nimekirja, ära muuda olemasolevaid kirjeid

### Kiire otsustamise juhend

**"Kas ma tohin seda faili muuta?"** - Kasuta seda vooskeemi:

```
Kas see on locations/ kaustas?
├─ JAH → ✅ Jätka! Ohutu muuta
└─ EI → Kas see on config/settings.py?
    ├─ JAH → ✅ Jätka! Ohutu muuta
    └─ EI → Kas see on locations/__init__.py või engine/game.py?
        ├─ JAH → 🟨 Ettevaatlik! Lisa ainult hoonete importe/registreerimisi
        └─ EI → 🚫 PEATU! Küsi enne isalt abi
```

### Mis juhtub, kui ma midagi kogemata katki teen?

Ära muretse! Siin on, mida teha:

1. **Git tuleb appi!** Isa on tõenäoliselt loonud sellele Git versioonikontrolli
   - Ta saab käivitada `git status`, et näha, mis muutus
   - Ta saab käivitada `git diff`, et näha täpselt, mida muutsid
   - Ta saab käivitada `git restore <failinimi>`, et muudatused failis tagasi võtta

2. **Loe veateadet** - Python ütleb sulle:
   - Millises failis on probleem
   - Millel real
   - Millist tüüpi viga (trükiviga, puuduv import jne)

3. **Levinud parandused:**
   - **SyntaxError:** Tavaliselt trükiviga või puuduv `:` või `)` või `"`
   - **NameError:** Püüdsid kasutada midagi, mis ei eksisteeri (kontrolli õigekirja!)
   - **ImportError:** Sinu impordi lauses on trükiviga või vale klassinimi
   - **IndentationError:** Sinu tühikud/tabulaatorid on valed (Python on selles range!)

4. **Küsi abi!** Näita isale:
   - Mida püüdsid teha
   - Millist faili muutsid
   - Veateadet

Pea meeles: **Mängu ei saa jäädavalt katki teha!** Kõike saab parandada. Keelatud tsoonid on lihtsalt selleks, et vältida frustratsiooni õppimise ajal.

---

## 2. Uue hoone lisamine

Hoone (building) on koht, kuhu mängija saab minna (näiteks Home, Food Store, Park jne). Siin on, kuidas omaenda hoone lisada!

### Samm-sammuline juhend

#### Samm 1: Kopeeri mallifail

1. Ava `locations` kaust  
2. Leia fail nimega `location_template.py`  
3. Tee sellest koopia  
4. Nimeta koopia ümber, näiteks `vet_clinic.py` (kasuta väiketähti ja allkriipse, mitte tühikuid!)

#### Samm 2: Muuda klassi nime

Ava uus fail ja leia rida faili alguses:

```python
class TemplateLocation(Building):
```

Muuda `TemplateLocation` vastavalt oma hoone nimele, näiteks:

```python
class VetClinic(Building):
```

**Nimekirjareegel:** kasuta CamelCase-stiili — iga sõna algab suure tähega ja sõnade vahel pole tühikuid.  
Näited:
- `VetClinic` ✓  
- `PizzaShop` ✓  
- `DogPark` ✓  
- `vet_clinic` ✗ (ära kasuta allkriipse klassinimedes)

#### Samm 3: Määra hoone omadused

Leia `__init__` sektsioon (umbes 28. real). Muuda järgmised väärtused:

```python
def __init__(self):
    super().__init__(
        name="Vet Clinic",          # ⭐ Nimi, mida mängus kuvatakse
        tile_x=8,                   # ⭐ X-asukoht kaardil (0-24)
        tile_y=3,                   # ⭐ Y-asukoht kaardil (0-17)
        color=(200, 100, 255),      # ⭐ Värv (R, G, B)
        entrance_side='south',      # ⭐ Kus on uks!
        sprite='vet'                # ⭐ Valikuline: pildi nimi
    )
```

Selgitus:

- **name** – tekst, mida mängija näeb  
- **tile_x / tile_y** – asukoht kaardil (0-24, 0-17)  
  - kaart on 25x18 ruutu, iga ruut on 32 pikslit  
  - keskpunktis on Home (12, 5)  
- **color** – värvikood RGB formaadis  
- **entrance_side** – määrab, millisest küljest mängija hoonesse siseneb (`south`, `north`, `east`, `west`)  
- **sprite** – (valikuline) pildi nimi `images` kaustas (ilma `.png` lõpeta)

#### Samm 4: Määra, mis juhtub sisenemisel

Leia `enter` meetod (umbes 36. real). Siia kirjutatakse, mis juhtub, kui mängija vajutab hoone juures **E**.

Näide – loomakliinik, kus saab koera ravida:

```python
def enter(self, game):
    from ui.menu import Menu
    menu = Menu("VET CLINIC")

    def checkup():
        if game.money >= 20:
            game.money -= 20
            game.hunger.change(10)
            game.happiness.change(10)
            game.show_message("Dog got a checkup! Feels better!")
        else:
            game.show_message("Need $20 for a checkup!")

    menu.add_option("Get checkup ($20)", checkup)
    menu.show()
    game.current_menu = menu
```

#### Samm 5: Registreeri hoone mängus

**a. Ava `locations/__init__.py` ja lisa oma hoone importide sekka:**

```python
from locations.vet_clinic import VetClinic
```

Ja lisa ka `__all__` loendisse:
```python
__all__ = ['Home', 'FoodStore', ..., 'VetClinic']
```

**b. Ava `engine/game.py` ja lisa oma hoone nimekirja `_setup_buildings()` meetodis:**

```python
VetClinic(),  # Lisa see rida
```

#### Samm 6: Testi!

1. Käivita mäng: `python main.py`  
2. Mine oma hoone juurde  
3. Vajuta **E**  
4. Kontrolli, kas kõik töötab

---

## 3. Uue tegevuse lisamine hoonesse

Näide: lisa Food Store'is uus tegevus "Buy Medicine".

1. Ava `locations/food_store.py`  
2. Leia `enter()` meetod  
3. Lisa oma tegevus enne `menu.show()` rida:

```python
def buy_medicine():
    medicine_price = 15
    if game.money >= medicine_price:
        game.money -= medicine_price
        game.hunger.change(20)
        game.happiness.change(5)
        game.show_message("Bought medicine! Dog feels better!")
    else:
        game.show_message("Need $15!")
menu.add_option("Buy medicine ($15)", buy_medicine)
```

---

## 4. Mängu seadete muutmine

Ava fail `config/settings.py`. Seal saad muuta kõike alates raskusastmest kuni liikumiskiiruseni.

Näited:
- `STARTING_MONEY = 1000` – alustad palju rahaga  
- `HUNGER_DECAY = 10.0` – koer jääb aeglaselt näljaseks  
- `FOOD_PRICE = 1` – toit on peaaegu tasuta  
- `ROAD_MOVE_COOLDOWN = 0.1` – liikumine on kiire

---

## Kiirnimekiri

### Uue hoone lisamine
☑ Kopeeri `location_template.py`  
☑ Muuda klassi nimi  
☑ Sea `name`, `tile_x`, `tile_y`, `color`, `entrance_side`  
☑ Lisa `enter()`  
☑ Lisa import `__init__.py` ja `game.py`  
☑ Testi mängus  

### Uue tegevuse lisamine
☑ Ava hoone fail  
☑ Leia `enter()`  
☑ Lisa tegevus ja `menu.add_option()`  
☑ Testi  

### Seadete muutmine
☑ Ava `config/settings.py`  
☑ Muuda väärtusi  
☑ Salvesta ja test  

---

## Levinud probleemid

- **Hoone ei ilmu:** kontrolli, et lisasid selle `__init__.py` ja `game.py`  
- **Ei saa sisse minna:** kontrolli `entrance_side` väärtust  
- **Mäng jookseb kokku:** kontrolli süntaksit `enter()` meetodis  

---
