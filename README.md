# UserOnionAsync

Primer backend aplikacije koja demonstrira onion arhitekturu kroz upravljanje korisničkim nalozima i asinhronu obradu operacija.

Projekat je arhitekturni primer — fokus je na izolaciji poslovne logike i pravilnoj organizaciji slojeva, a ne na produkcionom sistemu za zadatke.

## Svrha projekta
### Cilj projekta je demonstracija:

-**razdvajanja poslovne logike (domain) od infrastrukture**

-**asinhronih operacija nad korisnicima**

-**testabilne poslovne logike bez baze podataka**

-**implementacije onion arhitekture u Python/Flask okruženju**

## Arhitektura

### Projekat je organizovan po onion principu:

-**presentation   → HTTP interfejs / API sloj (Flask rute + validacija zahteva)**
-**application    → use case logika (rad sa domain entitetima)**
-**domain         → entiteti i interfejsi repozitorijuma**
-**infrastructure → ORM modeli, baza, repozitorijumi, servisi (audit, queue)**

## Slojevi detaljno

### Domain sloj

#### Entitet User i interfejs UserRepository

- **Ne zavisi od baze ni framework-a**

### Application sloj

#### Use case-ovi:

- **register_user**

- **login_user**

- **deactivate_inactive_users**

- **get_active_users**

- **get_deactivated_users**

**Radi isključivo sa domain entitetima**

### Infrastructure sloj

- **ORM modeli (User, AuditLog)**

- **SQLAlchemy repozitorijum (SQLAlchemyUserRepository)**

- **Servisi: audit logger, Redis queue za asinhrone zadatke**

### Presentation sloj (HTTP / API sloj)

- **Flask blueprint-i i rute (resources)**

- **Marshmallow schemas za validaciju zahteva/odgovora**

**Ne sadrži poslovnu logiku — samo prosleđuje podatke ka use case-ovima**

### Aplikacija (app/__init__.py)

- **Kreira Flask instancu**

- **Učitava konfiguraciju iz .env**

- **Inicijalizuje ekstenzije: SQLAlchemy, Migrate, JWT**

- **Postavlja Redis queue**

- **Registruje blueprint-e sa svim rutama**

### Funkcionalnosti
#### Korisnici

- **Registracija i prijava korisnika (JWT autentifikacija)**

- **Pregled aktivnih i deaktiviranih korisnika**

#### Administracija

- **Asinhrona deaktivacija neaktivnih naloga**

- **Audit log svih akcija**

### Tehnologije

- **Flask**

- **Flask-Smorest (routing + schemas)**

- **SQLAlchemy**

- **PostgreSQL**

- **Redis + RQ (queue + worker)**

- **Flask-JWT-Extended**

- **Flask-Migrate**

- **Pytest**
