# Scheda Riassuntiva: Programmazione Orientata agli Oggetti (OOP)

L'OOP (Object-Oriented Programming) è un paradigma di programmazione che organizza il codice raggruppando **dati** e **funzioni** dentro entità chiamate **Oggetti**, modellate sugli elementi del mondo reale.

---

## 1. Classe vs. Oggetto (Istanza)
* **Classe:** È lo *stampo*, il progetto o la ricetta. Definisce la struttura generale, ma non occupa memoria come dato concreto.
* **Oggetto (Istanza):** È l'esemplare concreto creato a partire dalla classe. Da una sola classe puoi creare infiniti oggetti diversi.
* **Esempio:** `Carta` è la classe; il **7 di Cuori** e l'**Asso di Picche** sono due oggetti distinti. `Mazzo` è la classe; il **mazzo con 52 carte** è un oggetto.

## 2. Attributi (Lo Stato)
* Sono le **variabili interne** all'oggetto che ne descrivono le caratteristiche ("cosa *ha*" o "com'*è*").
* Ogni oggetto conserva i propri valori in modo indipendente dagli altri.
* **Esempio:** una `Carta` carta può avere gli attributi `seme = "cuori"`, `valore = 7`. il `Mazzo` potrebbe avere l'attributo `carte_rimanenti`.

## 3. Metodi (Il Comportamento)
* Sono le **funzioni definite dentro la classe** che descrivono le azioni che l'oggetto può compiere o subire ("cosa *sa fare*").
* **Esempio:** il `Mazzo` potrebbe avere i metodi `mischia()`, `pesca()`.

## 4. Costruttore (`__init__`) e `self`
* **`__init__`:** È il metodo speciale eseguito automaticamente nel momento in cui crei un nuovo oggetto, utilizzato per impostare i suoi attributi iniziali.
* **`self`:** È il riferimento all'oggetto specifico che sta eseguendo il codice in quel momento (serve a distinguere gli attributi di un oggetto da quelli di un altro).

```python
class Carta:
    def __init__(self, seme, valore):  # Costruttore
        self.seme = seme              # Attributo
        self.valore = valore          # Attributo

    def __repr__(self):               #  Metodo speciale che definisce la rappresentazione testuale ufficiale
        return f"{self.valore} di {self.seme}"

# Creazione di due oggetti (istanze)
c1 = Carta("cuori", "7")
c2 = Carta("picche", "asso")
```

## 5. Composizione (Oggetti dentro altri Oggetti)
* È la tecnica per costruire sistemi complessi inserendo un oggetto dentro un altro (relazione **"ha un"**).
* **Esempio:** Un oggetto `Mazzo` **ha una** lista di oggetti `Carta`. Un `Player` **ha una** mano formata da oggetti `Carta`.

## 6. Incapsulamento e Astrazione
* **Incapsulamento:** L'oggetto protegge i propri dati interni e offre all'esterno solo i metodi sicuri per interagire con essi.
* **Astrazione:** Chi usa l'oggetto non deve sapere *come* funziona il codice al suo interno, ma solo *cosa* fa (es. chiami `mazzo.pesca()` senza preoccuparti di come viene gestita la lista interna).


## 7. Ereditarietà e polomorfismo (Avanzati)

* **Ereditarietà:** Creare una classe figlia che eredita attributi e metodi da una classe madre (es. creare una classe `Banco` che eredita da `Player`, aggiungendo la regola automatica *"pesca finché hai meno di 17"*).
* **Polimorfismo:** Oggetti diversi che rispondono allo stesso comando in modo diverso (es. `player.gioca_turno()` chiede  all'utente se vuole pescare o fermarsi, mentre `banco.gioca_turno()` decide in automatico).
---

## Tabella di riepilogo rapido

| Concetto | Domanda guida | Esempio nel codice (Python) |
| :--- | :--- | :--- |
| **Classe** | Che tipo di entità sto progettando? | `class Player:` |
| **Oggetto** | Quale esemplare specifico sto usando? | `p1 = Player("Marco")` |
| **Attributo** | Quali dati possiede? | `p1.mano`, `p1.fiches` |
| **Metodo** | Quali azioni può eseguire? | `p1.pesca_carta(mazzo)` |
| **Composizione** | Quali altri oggetti contiene? | `self.mano = [Carta(...), Carta(...)]` |
