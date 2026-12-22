Description of the ActivityDefinitions and Activity TaskDefinitions that need to be provisioned

# ActivityDefinition

### Shop Opening
name = Winkelopening
Description = Een opening van de winkel op een bepaalde dag, gedurende een vastgestelde tijd
ActivityTaskDefinitions = Reception, Cashier, Groceries

### Goods Transport
name = Goederen Transport
Description = Ophalen en afleveren van goederen voor de winkel
ActivityTaskDefinitions = Driver, Co-Rider,

### Shop Maintenance
Name = Winkel Onderhoud
Description = Onderhoudstaken voor de winkel
ActivityTaskDefinitions = Cleaning, Restocking 

# ActivityTaskDefinition

### Reception
Name: Receptie
Definition: Ontvangen van de klanten in de winkel
NumberOfVolunteers: 1
### Cashier
Name: Kassa
Definition: Bedienen van de kassa in de winkel
NumberOfVolunteers: 1

### Groceries
Name: Groenten
Definition: Bedienen van de kassa in de winkel, openings kassa maken, kassa afsluiten
NumberOfVolunteers: 2

## Driver
Name: Chauffeur
Definition: Rijden met de wagen om goederen naar de winkel te brengen
NumberOfVolunteers: 1

## Co-Rider
Name: Bijrijder
Definition: Helpt de chauffeur met goederen naar de winkel te brengen
NumberOfVolunteers: 1

## Cleaning
Name: Poetsen
Definition: Poetsen van de winkel
NumberOfVolunteers: 1

## Restocking
Name: Rekken bijvullen
Definition: De winkel rekken bijvullen en andere voorbereiding voor een winkel opening
NumberOfVolunteers: 1



