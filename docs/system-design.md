<!-- Címlap - anna -->

<div style="text-align: center; font-family: 'Segoe UI', Helvetica, Arial, sans-serif; color: #1f2a1d; padding-top: 90px;">
  <img src="images/logo.png" alt="Chess7ed logó" width="200" style="border-radius: 24px;">
  <div style="margin-top: 36px; font-size: 22px; letter-spacing: 1px; color: #356b2c; font-weight: 600;">Chess7ed</div>
  <div style="margin-top: 10px; font-size: 52px; font-weight: 700; line-height: 1.1; color: #1f3d1b;">Rendszerterv</div>
  <div style="width: 90px; height: 4px; background: #356b2c; margin: 28px auto; border-radius: 2px;"></div>
  <div style="font-size: 20px; color: #3d4a3a;">Online sakkplatform fejlesztése</div>
  <div style="margin-top: 8px; font-size: 16px; font-style: italic; color: #5c6b58;">Szoftverarchitektúrák tárgy, házi feladat</div>
  <div style="margin-top: 220px; font-size: 15px; font-style: italic; color: #5c6b58;">Készítették</div>
  <div style="margin-top: 12px; font-size: 16px; line-height: 1.8;">
    Borsik Balázs<br>
    Fehér Anna<br>
    Sipos Bence<br>
    Személyi Balázs András
  </div>
</div>

<div style="page-break-after: always;"></div>

---

## Tartalom

- [1. A rendszer célja és funkciói](#1-a-rendszer-célja-és-funkciói)
  - [1.1 Feladatkiírás](#11-feladatkiírás)
  - [1.2 A rendszer által biztosítandó funkciók](#12-a-rendszer-által-biztosítandó-funkciók)
- [2. Megvalósítás](#2-megvalósítás)
  - [2.1 Architektúra](#21-architektúra)
  - [2.2 Komponensek](#22-komponensek)
    - [2.2.1 API gateway (Envoy)](#221-api-gateway-envoy)
    - [2.2.2 Webes kliens (frontend)](#222-webes-kliens-frontend)
    - [2.2.3 platform-service (ASP.NET Core)](#223-platform-service-aspnet-core)
    - [2.2.4 game-service (NestJS)](#224-game-service-nestjs)
    - [2.2.5 engine-service (Python)](#225-engine-service-python)
    - [2.2.6 PostgreSQL (relációs adatbázis)](#226-postgresql-relációs-adatbázis)
    - [2.2.7 Redis (a futó játszmák tárolója)](#227-redis-a-futó-játszmák-tárolója)
    - [2.2.8 RabbitMQ (üzenetközvetítő)](#228-rabbitmq-üzenetközvetítő)
  - [2.3 Szolgáltatások közötti kommunikáció és interfészek](#23-szolgáltatások-közötti-kommunikáció-és-interfészek)
    - [2.3.1 Szerződések](#231-szerződések)
    - [2.3.2 A platform-service REST API-ja](#232-a-platform-service-rest-api-ja)
    - [2.3.3 A game-service Socket.IO-eseményei](#233-a-game-service-socketio-eseményei)
    - [2.3.4 Az engine-service HTTP API-ja](#234-az-engine-service-http-api-ja)
    - [2.3.5 A befejezett játszma eseménye](#235-a-befejezett-játszma-eseménye)
  - [2.4 Telepítési diagram](#24-telepítési-diagram)
    - [2.4.1 Helyi futtatás (Docker Compose)](#241-helyi-futtatás-docker-compose)
    - [2.4.2 Éles környezet (Azure)](#242-éles-környezet-azure)
  - [2.5 Hitelesítés és biztonság](#25-hitelesítés-és-biztonság)
    - [2.5.1 Bejelentkezés és tokenek](#251-bejelentkezés-és-tokenek)
    - [2.5.2 Jelszavak, jogosultságok és bemenetek](#252-jelszavak-jogosultságok-és-bemenetek)
    - [2.5.3 Hálózati és kérésbiztonság](#253-hálózati-és-kérésbiztonság)
  - [2.6 Fő folyamatok](#26-fő-folyamatok)
    - [2.6.1 Bejelentkezés és hitelesített kérés](#261-bejelentkezés-és-hitelesített-kérés)
    - [2.6.2 Párosítás és élő játszma két játékos között](#262-párosítás-és-élő-játszma-két-játékos-között)
    - [2.6.3 Játszma a gépi ellenfél ellen](#263-játszma-a-gépi-ellenfél-ellen)
    - [2.6.4 A befejezett játszma átadása és mentése](#264-a-befejezett-játszma-átadása-és-mentése)
    - [2.6.5 Játszmaelőzmények és visszajátszás](#265-játszmaelőzmények-és-visszajátszás)
  - [2.7 A játszma állapotai](#27-a-játszma-állapotai)
  - [2.8 Adat- és adatbázisterv](#28-adat--és-adatbázisterv)
    - [2.8.1 Az adatbázis entitás-relációs diagramja](#281-az-adatbázis-entitás-relációs-diagramja)
    - [2.8.2 Entitások](#282-entitások)
    - [2.8.3 A futó játszmák adatmodellje (Redis)](#283-a-futó-játszmák-adatmodellje-redis)
  - [2.9 GUI-terv](#29-gui-terv)
    - [2.9.1 Navigáció és átirányítások](#291-navigáció-és-átirányítások)
    - [2.9.2 Bejelentkezés és regisztráció](#292-bejelentkezés-és-regisztráció)
    - [2.9.3 Lobby](#293-lobby)
    - [2.9.4 Játszma](#294-játszma)
    - [2.9.5 Játszmaelőzmények](#295-játszmaelőzmények)
    - [2.9.6 Visszajátszás](#296-visszajátszás)
    - [2.9.7 Témák](#297-témák)
  - [2.10 Hibakezelés és hibatűrés](#210-hibakezelés-és-hibatűrés)
    - [2.10.1 Klienskapcsolat megszakadása és oldal-újratöltés](#2101-klienskapcsolat-megszakadása-és-oldal-újratöltés)
    - [2.10.2 Párhuzamos munkamenetek (több böngészőfül)](#2102-párhuzamos-munkamenetek-több-böngészőfül)
    - [2.10.3 Sakkmotor lassulása vagy hibája (AI játszma)](#2103-sakkmotor-lassulása-vagy-hibája-ai-játszma)
    - [2.10.4 RabbitMQ vagy platform-service elérhetetlensége parti végén](#2104-rabbitmq-vagy-platform-service-elérhetetlensége-parti-végén)
    - [2.10.5 game-service vagy Redis újraindulása](#2105-game-service-vagy-redis-újraindulása)
    - [2.10.6 Lejárt access token kezelése mérkőzés alatt](#2106-lejárt-access-token-kezelése-mérkőzés-alatt)
    - [2.10.7 Egységes hibakezelési formátum](#2107-egységes-hibakezelési-formátum)
  - [2.11 Skálázhatóság](#211-skálázhatóság)
    - [2.11.1 Szolgáltatások horizontális skálázhatósága](#2111-szolgáltatások-horizontális-skálázhatósága)
    - [2.11.2 Szűk keresztmetszetek és kezelésük](#2112-szűk-keresztmetszetek-és-kezelésük)
    - [2.11.3 Kapacitástervezés a követelményspecifikációhoz](#2113-kapacitástervezés-a-követelményspecifikációhoz)
    - [2.11.4 Skálázás az éles felhőkörnyezetben](#2114-skálázás-az-éles-felhőkörnyezetben)
  - [2.12 A nem funkcionális követelmények teljesítése](#212-a-nem-funkcionális-követelmények-teljesítése)
  - [2.13 Tesztelés](#213-tesztelés)
    - [2.13.1 Webes kliens (frontend)](#2131-webes-kliens-frontend)
    - [2.13.2 Platform-service](#2132-platform-service)
    - [2.13.3 Game-service](#2133-game-service)
    - [2.13.4 Engine-service](#2134-engine-service)
    - [2.13.5 Teljes rendszer és manuális tesztelés](#2135-teljes-rendszer-és-manuális-tesztelés)
- [3. Telepítési leírás](#3-telepítési-leírás)
  - [3.1 Helyi futtatás](#31-helyi-futtatás)
  - [3.2 Telepítés Azure-ba](#32-telepítés-azure-ba)
- [4. A program készítése során felhasznált eszközök](#4-a-program-készítése-során-felhasznált-eszközök)
- [5. Összefoglalás](#5-összefoglalás)
- [6. Továbbfejlesztési lehetőségek](#6-továbbfejlesztési-lehetőségek)
- [7. Hivatkozások](#7-hivatkozások)

<div style="page-break-after: always;"></div>

## 1. A rendszer célja és funkciói

### 1.1 Feladatkiírás

A feladat célja egy webes alkalmazás megvalósítása, amely lehetővé teszi a felhasználók számára a sakkjátékok
online lejátszását.

**Alapfunkciók:**

- Felhasználók kezelése (regisztráció, bejelentkezés).
- Sakkjátszma megvalósítása:
  - interaktív sakktábla,
  - 2 játékos közötti élő játszma lebonyolítása,
  - szabályok betartatása (mindegyik bábu megfelelően lép stb.).
- Korábbi játszmák eredményeinek és lépéseinek menedzsmentje.
- AI ellenfél (nem bonyolult motor pl. minimax algoritmus).

**Extra funkciók (min 1 választandó):**

- Élő-pontrendszer helyes implementálása (Wikipedia).
- Sáncolás, gyalogátváltoztatás bevezetése.
- Egyéb, közös megegyezés alapján.

### 1.2 A rendszer által biztosítandó funkciók

A rendszer célja, hogy a felhasználók böngészőből, valós időben játszhassanak sakkjátszmákat egy másik
felhasználó vagy a gépi ellenfél ellen, és később visszanézhessék a lejátszott játszmáikat. A feladatkiírás extra funkciói közül a sáncolást és a gyalogátváltoztatást, továbbá a sakkórát valósítottuk meg.

A felhasználó ezeket a funkciókat éri el a felületen:

- **felhasználói fiók** kezelése:
  - regisztráció felhasználónévvel, e-mail-címmel és jelszóval
  - bejelentkezés felhasználónévvel és jelszóval 
  - kijelentkezés
- **kétféle játékmód**:
  - élő játszma egy másik felhasználó ellen
  - játszma a gépi ellenfél ellen
- **a játszma lejátszása**:
  - a színeket mindkét esetben véletlenszerűen sorsolja a rendszer
  - egy felhasználónak egyszerre csak egy játszmája lehet
  - lépések az interaktív táblán, ahol egy bábu kiválasztásakor a tábla kiemeli azok szabályos lépéseit
  - a sakkóra mindkét játékosnak 10 percet ad a teljes játszmára, és mindkét játékosnál szinkronban jár
  - a játszmát bármikor fel lehet adni
  - megszakadt kapcsolat vagy az oldal újratöltése után a játszma ott folytatódik, ahol abbamaradt
- **a játszma vége**:
  - győzelem: matt, feladás, az ellenfél idejének lejárta
  - döntetlen: patt, háromszori ismétlés, ötvenlépéses szabály, anyaghiány, vagy az idő lejárta
  - megszakadás: ha a gépi ellenfél nem válaszol
- **korábbi játszmák megtekintése**:
  - a játszmák listájában látható az ellenfél, a szín, az eredmény és a dátum
  - egy játszma megnyitásakor látható a lépéslistája, és a lépések vizuálisan visszajátszhatóak a táblán

A funkciókat és a szereplőket az alábbi use-case diagram foglalja össze. A Vendég csak regisztrálni és bejelentkezni tud, a többi funkciót a bejelentkezett Felhasználó éri el.

```mermaid
flowchart LR
    guest(["Vendég"])
    user(["Felhasználó"])

    subgraph system["Online sakkplatform"]
        register("Regisztráció")
        login("Bejelentkezés")
        logout("Kijelentkezés")
        live("Élő játszma egy másik<br/>felhasználó ellen")
        bot("Játszma a gépi<br/>ellenfél ellen")
        move("Lépés")
        resign("Feladás")
        history("Korábbi játszmák<br/>listázása")
        replay("Játszma<br/>visszajátszása")
    end

    guest --- register
    guest --- login
    user --- logout
    user --- live
    user --- bot
    user --- history

    live -.->|"«include»"| move
    bot -.->|"«include»"| move
    resign -.->|"«extend»"| live
    resign -.->|"«extend»"| bot
    replay -.->|"«extend»"| history
```

*A rendszer use-case diagramja*

<div style="page-break-after: always;"></div>

## 2. Megvalósítás

### 2.1 Architektúra

A rendszer környezetét a C4 modell [1] rendszerkörnyezet-szintjén az alábbi ábra mutatja. A Vendég regisztrálhat és bejelentkezhet, a bejelentkezett Felhasználó pedig élő játszmát játszhat egy másik felhasználó vagy az AI ellenfél ellen, és megnézheti a korábbi játszmáit.

```mermaid
flowchart LR
    guest(["Vendég"])
    user(["Felhasználó"])
    platform["<b>Online sakkplatform</b><br/>webes sakkalkalmazás<br/>élő és AI elleni játszmákkal"]

    guest -->|"regisztrál, bejelentkezik"| platform
    user -->|"élő játszmát játszik,<br/>megnézi a korábbi játszmáit"| platform
```

*A rendszer környezete a C4 modell rendszerkörnyezet-szintjén*

A rendszert mikroszolgáltatás-architektúrában valósítottuk meg. A felbontás fő célja, hogy a valós idejű játékot és a nagy gépigényű sakkmotort leválasszuk a kevésbé kritikus funkcióktól, például a felhasználókezeléstől és a játszmaelőzményektől. Így a gépi ellenfél a többi szolgáltatástól függetlenül skálázható, és a futó játszmák akkor is folytatódnak, ha a felhasználókat kezelő szolgáltatás éppen nem érhető el. A komponensek technológiáját a feladatukhoz választottuk. A rendszer futás közben egyetlen külső szolgáltatástól sem függ, és minden futó komponense ingyenes, nyílt forráskódú szoftver.

A webes kliens egy TypeScriptben írt React [2] alkalmazás, amely SPA alkalmazásként fut a böngészőben. A React komponensekből építi fel a felületet, így a sakktábla, a sakkóra és a játszmalista önálló, újrahasznosítható részek, és a sakktáblához kész React-komponens is elérhető. SPA alkalmazás lévén az oldalak közötti váltás nem tölti újra az oldalt. A felület a szervertől érkező eseményekre azonnal frissül.

A szerver egyetlen belépési pontja egy API gateway, a webes klienstől érkező kérések mindegyike ezen keresztül megy. 

A folyamatban lévő játszmákat a game-service kezeli, amely NestJS [3] keretrendszerben, Node.js-en fut. A Node.js eseményvezérelt, nem blokkoló I/O-modellje sok egyidejű, hosszan élő kapcsolatot kevés erőforrással szolgál ki, egy élő játszma pedig szinte csak ilyen munkából áll, vagyis a kliensek, a Redis és a sakkmotor válaszára való várakozásból. A NestJS beépítve támogatja a Socket.IO-alapú WebSocket-kapcsolatokat, és modulokba szervezi a kódot. Mivel a frontend és a game-service is TypeScriptben készül, mindkettő ugyanazt a sakkszabály-könyvtárat, a chess.js-t [4] használja. Így a kliensen kiemelt szabályos lépések pontosan azok, amelyeket a szerver elfogad, a lépés szabályosságáról viszont mindig a game-service dönt. A folyamatban lévő játszmák állapotát Redisben tárolja el, a befejezett játszmákat pedig RabbitMQ üzenetsorba rakja be.

A gépi ellenfelet az engine-service adja, amely Pythonban készült. A python-chess [5] könyvtár ellenőrzi a kapott állást, és a Stockfish [6] sakkmotort a szabványos UCI protokollon keresztül, mélységi és időkorláttal futtatja, így ehhez a szolgáltatásnak nincs saját kódja. A Stockfish a legerősebb nyílt forráskódú sakkmotor, és ugyanabban a konténerben fut, mint a szolgáltatás. A HTTP API-t a FastAPI [7] keretrendszer adja, amely a kéréseket a modelljük alapján validálja.

A nem folyamatban lévő játékkal kapcsolatos funkciókat, vagyis a felhasználókezelést, a munkameneteket és a játszmák hosszú távú eltárolását a platform-service látja el, amely ASP.NET Core [8] alapú. Az ASP.NET Core Identity kész megoldást ad a felhasználói fiókok tárolására és a jelszavak biztonságos hashelésére, az Entity Framework Core pedig paraméterezett lekérdezésekkel éri el az adatbázist, és migrációkkal kezeli a sémát. A C# erős típusossága és a keretrendszer beépített OpenAPI-támogatása pontosan leírt REST API-t ad. A játszmákat ez a mikroszolgáltatás veszi le a RabbitMQ üzenetsorból és teszi be a PostgreSQL adatbázisba, ahonnan elő is tudja venni a játszmaelőzmények lekérdezésekor.

A rendszer konténereit és a köztük lévő kapcsolatokat a C4 modell konténerszintjén a következő ábra mutatja.

```mermaid
flowchart TB
    browser(["Böngésző a React SPA-val"])

    subgraph system["Online sakkplatform"]
        envoy["<b>Envoy</b><br/>API gateway"]
        frontend["<b>frontend</b><br/>nginx, statikus fájlok"]
        platform["<b>platform-service</b><br/>ASP.NET Core"]
        game["<b>game-service</b><br/>NestJS"]
        engine["<b>engine-service</b><br/>Python, Stockfish"]
        postgres[("PostgreSQL")]
        redis[("Redis")]
        rabbit[["RabbitMQ"]]
    end

    browser -->|"HTTPS, WSS"| envoy
    envoy -->|"statikus fájlok"| frontend
    envoy -->|"REST"| platform
    envoy -->|"Socket.IO"| game
    game -->|"gépi lépés HTTP-n"| engine
    game -->|"futó játszmák"| redis
    game -->|"befejezett játszmák"| rabbit
    rabbit -->|"befejezett játszmák"| platform
    platform -->|"felhasználók, munkamenetek,<br/>játszmaelőzmények"| postgres
```

*A rendszer konténerei a C4 modell konténerszintjén*

- Az **Envoy gateway** az egyetlen belépési pont a webes klienstől. Lezárja a TLS-kapcsolatot, ellenőrzi az access tokent, és az útvonal alapján továbbítja a kérést a megfelelő szolgáltatásnak.
- A **frontend** a React alkalmazás statikus fájljait szolgálja ki egy nginx-konténerből, maga az alkalmazás a böngészőben fut.
- A **platform-service** kezeli a felhasználói fiókokat és a munkameneteket, kiadja az access tokeneket, és tárolja a játszmaelőzményeket.
- A **game-service** vezeti a folyamatban lévő játszmákat, párosítja a játékosokat, ellenőrzi a lépéseket és méri az időt. A klienssel Socket.IO-kapcsolaton keresztül kommunikál.
- Az **engine-service** egy adott állásra kiszámítja az AI ellenfél lépését a Stockfish motorral.
- A **PostgreSQL** a platform-service hosszú távú adatait tárolja.
- A **Redis** a folyamatban lévő játszmák állapotát, a párosítási sort és a még el nem küldött eseményeket tárolja.
- A **RabbitMQ** a befejezett játszmákat juttatja el a game-service-től a platform-service-hez.

Az architektúra ára, hogy a szolgáltatások közötti kommunikációt is meg kellett tervezni. A game-service szinkron HTTP-kéréssel kéri el a gépi lépést, mert a játszma a válasz nélkül nem folytatódhat. A befejezett játszmát viszont aszinkron üzenettel adja át, hogy az akkor is megmaradjon, ha a platform-service éppen nem fut. A szolgáltatások három nyelven készülnek, ezért a köztük lévő interfészeket gépileg olvasható szerződések írják le, a REST interfészeket OpenAPI, a WebSocket-eseményeket és az üzeneteket AsyncAPI formátumban.

A kódtárak a polyrepo elvet követik, vagyis minden telepítési egységnek saját Git-repója van a szoftarch-chess-platform GitHub-szervezetben.

| Repó | Tartalom |
|---|---|
| frontend | a React alkalmazás |
| game-service | a NestJS játékszolgáltatás |
| engine-service | a Python AI szolgáltatás |
| platform-service | az ASP.NET Core platformszolgáltatás |
| infra | a Docker Compose fájlok, a gateway konfigurációja, a szkriptek, a szolgáltatások közötti szerződések és a rendszer dokumentációja |

Minden szolgáltatás a saját repójának CI-folyamatában építi a konténerképét, és egy verziócímkénél feltölti a GitHub Container Registrybe. Az infra repó Compose fájljai ezekre a képekre hivatkoznak, fejlesztéskor pedig a szomszédos mappákba klónozott repókból is építhetnek. Így egy verzió képét egyszer építjük, és mindenhol ugyanazt futtatjuk, ahogy a Twelve-Factor App [9] a build, a kiadás és a futtatás szétválasztásáról írja. A szerződések egy helyen és verziózva vannak, ezért a három nyelven írt szolgáltatás ugyanabból a forrásból dolgozik, és egy szerződés változását az érintett szolgáltatások gazdái is látják.

Egy monolit egyszerűbb lett volna, mert nem kellene hozzá gateway, üzenetközvetítő és szolgáltatások közötti szerződés. A sakkmotor és a valós idejű kapcsolatok azonban ugyanazokon az erőforrásokon osztoznának a felhasználókezeléssel, és a rendszert csak egészében lehetne skálázni. A szerződéseket a szolgáltatók saját repójában is tarthattuk volna, de akkor minden fogyasztónak egy másik szolgáltatás repójában kellene keresnie őket, ezért kerültek a közös infra repóba.

### 2.2 Komponensek

A rendszer komponensei jól elkülönülő felelősségeket látnak el: a frontend biztosítja a böngészős felületet, az Envoy az egyetlen külső belépési pont, a platform-service a felhasználói fiókokat és a játszmaelőzményeket kezeli, a game-service pedig a valós idejű játékmenetért felel. Az engine-service számítja a gépi ellenfél lépéseit; a PostgreSQL, a Redis és a RabbitMQ rendre a tartós adatokat, az aktív játszmák állapotát és az aszinkron eseményátadást támogatja. Az alfejezetek bemutatják az egyes komponensek célját, felelősségeit, technológiai választásait és indoklását, valamint – ahol ez segíti a megértést – belső felépítésüket és kapcsolataikat.

#### 2.2.1 API gateway (Envoy)

Célja, hogy a böngésző egyetlen címen érje el a rendszer minden részét, vagyis a frontend statikus fájljait, a platform-service REST API-ját és a game-service WebSocket-kapcsolatait. Mivel minden egy originről érkezik, CORS-ra nincs szükség. A gateway az access tokeneket is ellenőrzi, így ezt a logikát nem kell C#-ban és TypeScriptben is megírni, és egy érvénytelen kérés el sem jut a szolgáltatásokig. Ez a gateway offloading minta [10].

Az első felelőssége az útvonalak szerinti továbbítás. Az Envoy a sorrendben első illeszkedő útvonalat választja.

| Útvonal | Cél | Access token |
|---|---|---|
| `POST /api/auth/login` | platform-service, bejelentkezés | nem kell, a kísérletek száma címenként korlátozott |
| az `/api/auth` többi végpontja | platform-service, regisztráció, frissítés és kijelentkezés | nem kell |
| az `/api` többi végpontja | platform-service | kötelező |
| `/ws/game` | game-service, élő játszma | kötelező |
| minden más útvonal | frontend | nem kell |

A game-service-nek nincs REST útvonala. Egy élő játszma minden művelete Socket.IO-esemény a `/ws/game` útvonalon, így az `/api` teljes egészében a platform-service-hez tartozik.

A gateway zárja le a TLS-kapcsolatot. Csak HTTPS-en figyel, HTTP/2-t és HTTP/1.1-et is elfogad, a WebSocket-kapcsolatok pedig WSS-en épülnek fel. Mögötte a konténerek a Docker-hálózatokon titkosítatlan HTTP-n kommunikálnak, ezek a hálózatok nem hagyják el a gépet.

Az access tokent az Envoy `jwt_authn` szűrője [11] ellenőrzi. A tokent a `__Host-access-token` cookie-ból vagy az `Authorization` fejlécből olvassa, és ellenőrzi az ES256 aláírást, a kiállítót, a célközönséget és a lejáratot. A nyilvános kulcsot egy helyi fájlból olvassa, így indításkor sem függ a platform-service-től. Érvényes token esetén a token `sub` claimjét az `x-user-id`, a `preferred_username` claimjét pedig az `x-user-name` fejlécbe teszi, és a szolgáltatások ebből a két fejlécből tudják meg, ki a felhasználó. Ezeket a fejléceket a gateway minden beérkező kérésből eltávolítja, ezért a kliens nem tudja hamisítani őket.

Két rövid Lua-szkript ellenőrzi a kérések originjét. Egy másik originről érkező WebSocket-kézfogást és adatot módosító API-kérést a gateway 403-as válasszal elutasít. Ehhez a böngésző által beállított `Sec-Fetch-Site` és `Origin` fejlécet vizsgálja, amelyet egy weboldal nem tud megváltoztatni. Ez véd a CSRF-támadások ellen, amelyekben egy idegen oldal a felhasználó cookie-jaival küldene kérést.

A bejelentkezési kísérleteket a gateway token bucket algoritmussal [12] korlátozza, amelyben minden kliens IP-címnek saját vödre van. Egy vödörben legfeljebb 30 token fér el, és 2 másodpercenként egy új token kerül bele, így egy címről egyszerre 30 kísérlet lehetséges, utána 2 másodpercenként egy. A korlátot túllépő kérés 429-es választ kap, és nem jut el a platform-service-hez. Az értékek a Supabase jelszavas bejelentkezésének alapértelmezéseit követik [13], így egy elgépelt jelszó vagy több, egy NAT mögötti felhasználó sem ütközik a korlátba. A korlátozás az origin ellenőrzése után következik, így egy idegen oldal a látogatói böngészőjéből küldött kérésekkel sem tudja elhasználni a látogatók kísérleteit. Felhasználónkénti korlát szándékosan nincs, mert a rendszerben nincs fiók-helyreállítás, így egy zárolás véglegesen kizárná a felhasználót, és bárki kizárhatna bárkit. A korlát címenként számol, így a több címről érkező próbálkozásokat nem fogja össze.

A gateway a Docker szolgáltatásnevét a szolgáltatás minden példányának címére feloldja, így a felskálázott példányok között is elosztja a kéréseket. A WebSocket-útvonalakon a kérés időkorlátja ki van kapcsolva, a tétlenségi időkorlát pedig az alapértelmezett 5 perc helyett egy óra, így egy hosszú játszma kapcsolata sem szakad meg. Végül minden kérésről egy naplósort ír a konténer standard kimenetére.

A választott technológia az Envoy Proxy 1.40 a hivatalos konténerképből, statikus YAML-konfigurációval. Azért választottuk, mert ingyenesen és beépítve tudja mindazt, amire szükségünk van. A JWT-ellenőrző szűrője cookie-ból is olvassa a tokent, helyi kulcsfájllal is működik, útvonalanként beállítható, és a claimeket fejlécekbe tudja tenni. Emellett IP-címenkénti rate limitinget, terheléselosztást, hibatűrési eszközöket, például circuit breakert és újrapróbálkozást, valamint részletes statisztikákat kínál. Csak konfigurációból áll, így nincs saját kódja, és aktív CNCF-projekt.

A legtöbb népszerű alternatívánál a JWT-ellenőrzés fizetős. A Traefik JWT-middleware-e csak a fizetős Traefik Hubban, az NGINX JWT-modulja csak a kereskedelmi NGINX Plusban érhető el, a Kong nyílt forrású változata pedig a 3.10-es verzió óta licenc nélkül nem használható. A .NET-alapú YARP technikailag megfelelő lett volna, de saját C#-kódot és külön projektet igényelt volna, és kevesebb beépített hibatűrést ad.

A belső felépítését tekintve az Envoy egy kérést egymás után következő szűrőkön vezet át, ezt mutatja az alábbi ábra. Minden szűrő csak azokon az útvonalakon fut, amelyek bekapcsolják, így a rate limit csak a bejelentkezésen, a JWT-ellenőrzés pedig csak a kötelező tokenes útvonalakon működik.

```mermaid
flowchart LR
    client(["Böngésző"])
    tls["<b>TLS-listener</b><br/>8443-as port"]
    hcm["<b>HTTP connection manager</b><br/>útvonal-normalizálás,<br/>access log"]
    lua["<b>Lua</b><br/>origin ellenőrzése"]
    rl["<b>Local rate limit</b><br/>bejelentkezési kísérletek"]
    jwt["<b>jwt_authn</b><br/>access token,<br/>identitásfejlécek"]
    router["<b>Router</b><br/>útvonal szerinti klaszter"]
    fe["frontend"]
    ps["platform-service"]
    gs["game-service"]

    client --> tls --> hcm --> lua --> rl --> jwt --> router
    router --> fe
    router --> ps
    router --> gs
```

*Az Envoy szűrőlánca egy kérés útján*

Megjelenése a kódban az infra repó `envoy/envoy.yaml` fájlja. A konfigurációt, a TLS-tanúsítványt és a tokenek nyilvános kulcsát a Compose csak olvashatóan csatolja a konténerbe, a tokeneket aláíró titkos kulcs pedig nem kerül a gatewayhez. Az Envoy adminisztrációs felülete csak a konténeren belül figyel, és csak a health check használja.

#### 2.2.2 Webes kliens (frontend)

Célja, hogy a felhasználó böngészőből érje el a rendszer minden funkcióját. A felelősségei a következők.

- Megjeleníti az oldalakat, és a bejelentkezéstől függően engedi vagy irányítja át a felhasználót.
- A platform-service REST API-ján kezeli a fiókot, és lekéri a játszmaelőzményeket.
- A game-service-szel Socket.IO-kapcsolatot tart, amíg a felhasználó be van jelentkezve, és ennek eseményeiből vezeti az élő játszma állapotát.
- Megjeleníti a sakktáblát, kiemeli a kiválasztott bábu szabályos lépéseit, és elküldés előtt ellenőrzi a lépést. A lépésről végül mindig a game-service dönt.
- Visszajátssza a befejezett játszmákat.

A választott technológia a React 19 TypeScripttel, a Vite build-eszközzel. A fő könyvtárakat az alábbi táblázat mutatja.

| Könyvtár | Felhasználás |
|---|---|
| React Router 8 | az útvonalak és a bejelentkezéshez kötött oldalak |
| TanStack Query 5 | a REST API-ból kapott adatok gyorsítótárazása és frissítése |
| Zustand | az élő játszma állapota |
| socket.io-client | a kapcsolat a game-service-szel |
| chess.js | a szabályos lépések, a lépés ellenőrzése, a visszajátszás |
| react-chessboard | a sakktábla |
| Chakra UI 3 | a komponensek és a téma |

A szerveradatok és az élő játszma állapota külön eszközt kapott, mert másképp változnak. A REST-adatokat a kliens lekéri és gyorsítótárazza, ezt a TanStack Query kész megoldással adja. Az élő játszmát viszont a szerver eseményei folyamatosan módosítják, és ezek React-komponenseken kívül is érkeznek, ezért egyetlen Zustand-tárolóba kerülnek. A komponensek csak a nekik szükséges részt olvassák, így az idő múlása csak a sakkórát rajzolja újra.

A belső felépítés rétegekre bomlik. Az oldalak és a komponensek a szolgáltatásokat saját interfészeken keresztül érik el.

```mermaid
flowchart TD
    pages["<b>Oldalak és komponensek</b><br/>pages, lobby, game, auth, layout"]
    state["<b>Állapot</b><br/>TanStack Query, Zustand-tároló"]
    api["<b>Saját interfészek</b><br/>AuthApi, GamesApi, GameSocket"]
    real["<b>Kliensek</b><br/>HTTP-kliens, socket.io-client"]

    pages --> state --> api --> real
```

*A frontend rétegei*

| Mappa | Tartalom |
|---|---|
| `pages` | az oldalak |
| `auth`, `lobby`, `game`, `layout` | az oldalak részei, például az űrlapok, a sakktábla, a sakkóra és az élő játszma tárolója |
| `api` | a szolgáltatások interfészei, a klienseik és a szerződések típusai |
| `routing` | a bejelentkezéshez kötött oldalak őrei |
| `app`, `theme` | a közös beállítások, a gyorsítótár és a téma |

A kliens minden kérést relatív címre küld, így ugyanaz a build minden környezetben működik. A konténerképben egy nem root felhasználóként futó nginx szolgálja ki a statikus fájlokat, és minden ismeretlen útvonalra az `index.html`-t adja vissza, így egy oldal közvetlen linkről is betölt.

Megjelenése a kódban a frontend repó `src` mappája.

#### 2.2.3 platform-service (ASP.NET Core)

Célja, hogy kiszolgálja a rendszer hosszú távú, nem valós idejű funkcióit. A felelősségei a következők.

- Regisztrációkor létrehozza a felhasználói fiókot, bejelentkezéskor ellenőrzi a felhasználónevet és a jelszót.
- Kiadja az access tokeneket és a refresh tokeneket, és kezeli a munkameneteket. Frissítéskor lecseréli a refresh tokent, kijelentkezéskor visszavonja a munkamenetet.
- Visszaadja a bejelentkezett felhasználó azonosítóját és nevét, mert a kliens a HttpOnly cookie-ban lévő tokenből ezt nem tudja kiolvasni.
- Fogadja a befejezett játszmák eseményeit a RabbitMQ-ból, és elmenti a játszmákat.
- Lapozva listázza a bejelentkezett felhasználó játszmáit, és visszaad egy játszmát a lépéseivel.

Az access tokeneket maga nem ellenőrzi. A felhasználót a gateway által beállított `x-user-id` és `x-user-name` fejlécekből ismeri meg, és csak a gatewayen keresztül érhető el.

A választott technológia a .NET 10 és az ASP.NET Core. A szolgáltatás fő könyvtárait és a szerepüket az alábbi táblázat mutatja.

| Könyvtár | Felhasználás |
|---|---|
| ASP.NET Core | a webes keretrendszer, controller alapú API |
| Entity Framework Core 10 az Npgsql szolgáltatóval | az adatbázis elérése és a migrációk |
| ASP.NET Core Identity | a felhasználói fiókok tárolása és a jelszavak hashelése |
| FluentValidation | a bemenetek validálása |
| Microsoft.IdentityModel.JsonWebTokens | az access tokenek aláírása |
| RabbitMQ.Client | a befejezett játszmák fogadása |
| a beépített OpenAPI és a Scalar | az API kipróbálható leírása fejlesztői módban |

Az ASP.NET Core Identity [14] normalizálja a felhasználóneveket és az e-mail-címeket, így a kis- és nagybetűtől független egyediség vele együtt jár, a jelszavakat pedig sózott PBKDF2-vel hasheli. Az Identity végpontjait és cookie-jait nem használjuk, mert a tokeneket a szolgáltatás maga adja ki. A JWT-könyvtár ES256 aláírást ír, és kiszámítja a kulcs ujjlenyomatát, így a szolgáltatásnak nincs saját kriptográfiai kódja. A RabbitMQ-t a hivatalos kliensen keresztül, üzenetkezelő könyvtár nélkül használjuk, mert az üzenetek borítékát a szerződés rögzíti, egy olyan könyvtár pedig, mint a MassTransit, a saját borítékát és elnevezéseit hozná.

A konténerkép a Microsoft shell és csomagkezelő nélküli, úgynevezett chiseled képére épül, és a szolgáltatás nem root felhasználóként fut. Mivel a képben curl sincs, a health checket egy kis .NET konzolalkalmazás végzi, amely a kép része, ahogy a .NET csapata is javasolja [15].

A belső felépítése a Clean Architecture [16] elvét követi négy projektben. A belső rétegek nem ismerik a külsőket, ezt a projektreferenciák biztosítják, így a fordító ellenőrzi a függőségi szabályt. Az Application réteg portokat, vagyis interfészeket definiál, a külső rétegek pedig ezeket valósítják meg, és a függőséginjektálás köti össze őket. A rétegeket és a kapcsolataikat az alábbi ábra mutatja.

```mermaid
flowchart TD
    Api["<b>PlatformService.Api</b><br/>controllerek, HTTP pipeline,<br/>composition root"]
    App["<b>PlatformService.Application</b><br/>use case-ek, DTO-k, portok, validátorok"]
    Dom["<b>PlatformService.Domain</b><br/>entitások, domain szabályok"]
    Infra["<b>PlatformService.Infrastructure</b><br/>EF Core, Identity, access tokenek,<br/>a befejezett játszmák fogyasztója,<br/>a portok megvalósításai"]
    Probe["<b>PlatformService.HealthProbe</b><br/>a konténer health checkje"]
    Pg[("PostgreSQL")]
    Mq[["RabbitMQ"]]

    Api --> App
    Api --> Infra
    Infra --> App
    App --> Dom
    Infra -.-> Pg
    Infra -.-> Mq
    Probe -.->|"GET /health/ready"| Api
```

*A platform-service rétegei. A folytonos nyilak projektreferenciák, a szaggatott nyilak hálózati kapcsolatok.*

A Domain réteg tartalmazza az entitásokat és a domain szabályokat. Ide tartozik a befejezett játszma a játékosaival és az időkontrolljával, valamint a munkamenet a refresh tokenjeivel. A munkamenet `Refresh` metódusa valósítja meg a refresh tokenek cseréjének, türelmi idejének és újrafelhasználás-felismerésének szabályait, így ezek adatbázis nélkül, unit tesztekkel ellenőrizhetők. A réteg semmilyen projektre és NuGet-csomagra nem hivatkozik. Megjelenése a kódban a `PlatformService.Domain` projekt.

Az Application réteg tartalmazza a use case-eket, egy-egy interfésszel és megvalósítással. Az `IAuthService` regisztrál és beléptet, az `ISessionService` frissít és kiléptet, az `IUserService` visszaadja az aktuális felhasználót, az `IGameHistoryService` listázza és lekéri a játszmákat, az `IFinishedGameService` pedig rögzíti a befejezett játszmát. A use case-ek portokon keresztül érik el a külvilágot. Ezek az `IUserAccounts` a fiókokhoz, az `ISessionRepository` és az `IGameRepository` a két aggregátumhoz, az `IUnitOfWork` a mentéshez, az `IAccessTokenIssuer` a tokenekhez és az `ICurrentUser` a bejelentkezett felhasználóhoz. Itt vannak a validátorok, a DTO-k és azok a kivételek is, amelyekből hibaválasz lesz. A réteg nem függ az ASP.NET Core-tól és az EF Core-tól. Megjelenése a kódban a `PlatformService.Application` projekt.

Az Infrastructure réteg valósítja meg a portokat. Itt van a `PlatformDbContext`, amely egyben a Unit of Work, a két repository, az entitáskonfigurációk és a migrációk, az Identity felhasználótípusa és tárolója, valamint az access tokeneket aláíró osztály. Itt fut két háttérfolyamat is. A `GameFinishedConsumer` a RabbitMQ-ból fogadja a befejezett játszmákat, az `ExpiredSessionCleanup` pedig rendszeresen törli a lejárt refresh tokeneket és munkameneteket. Megjelenése a kódban a `PlatformService.Infrastructure` projekt.

Az Api réteg tartalmazza a controllereket, a gateway fejléceiből dolgozó hitelesítést, a hibakezelést és a kérésfeldolgozási láncot. A `Program.cs` a composition root, amely csak a rétegek egy-egy regisztráló metódusát hívja, és beállítja a middleware-ek sorrendjét. Megjelenése a kódban a `PlatformService.Api` projekt.

A health probe a rétegeken kívül álló kis konzolalkalmazás, amely semmilyen projektre nem hivatkozik. Egyetlen HTTP-kérést küld a szolgáltatás `/health/ready` végpontjára, és a válasz alapján lép ki. Megjelenése a kódban a `PlatformService.HealthProbe` projekt.

A rétegek a minta N-rétegű bontásának az alábbiak szerint felelnek meg. A lényeges különbség, hogy az N-rétegű felépítésben az üzleti logika függ az adathozzáférési rétegtől, itt viszont az Infrastructure függ az Application rétegtől, és az üzleti logika csak a saját portjait ismeri.

| Clean Architecture réteg | Az N-rétegű megfelelője |
|---|---|
| Domain | az adatdefiníciók és az üzleti szabályok |
| Application | az üzleti logikai réteg |
| Infrastructure | az adathozzáférési réteg és a külső rendszerek elérése |
| Api | a felhasználói felület helyett a HTTP API |

Egy kérés a szolgáltatáson belül az alábbi middleware-eken halad át, ebben a sorrendben.

```mermaid
flowchart LR
    gateway(["Envoy gateway"])
    fh["ForwardedHeaders"]
    eh["ExceptionHandler és<br/>StatusCodePages"]
    corr["Korrelációs azonosító"]
    authn["Hitelesítés a<br/>gateway fejléceiből"]
    authz["Alapértelmezett<br/>engedélyezés"]
    ctrl["Controller"]

    gateway --> fh --> eh --> corr --> authn --> authz --> ctrl
```

*A platform-service middleware-láncának sorrendje*

Az első lépés a kliens IP-címét és a sémát csak a beállított belső hálózatokról érkező továbbítási fejlécekből veszi át. HTTPS-átirányítás, HSTS, CORS és rate limiting itt nincs, mert ezeket a gateway végzi. A következő lépés a kivételeket és a törzs nélküli hibaválaszokat egységes hibaválasszá alakítja. Ezután a gateway `x-request-id` fejléce korrelációs azonosítóként a naplózás hatókörébe kerül, így egy kérés naplósorai összekapcsolhatók. A hitelesítés az `x-user-id` és az `x-user-name` fejlécből állítja össze a felhasználót, és sikertelen, ha az azonosító nem UUID, vagy a név üres. Az alapértelmezett engedélyezés minden végponton bejelentkezett felhasználót kér, kivéve a regisztrációt, a bejelentkezést, a frissítést, a kijelentkezést, a health checkeket és fejlesztői módban az API leírását. Végül a controller továbbadja a kérést egy use case-nek, és visszaadja az eredményt.

A bemeneteket a FluentValidation [17] ellenőrzi az Application rétegben, minden kérés- és parancstípushoz saját validátor tartozik, és egy use case első lépése mindig a validálás. A fiókok szabályai és a hibaüzenetek szövege ugyanazok, mint a frontenden. A jelszó és az e-mail-cím hosszát a frontend és a szolgáltatás is Unicode kódpontokban számolja, így ugyanarra a szövegre ugyanazt a hosszt kapják. A befejezett játszma eseményének validátora a szerződés szabályait ellenőrzi, például hogy minden lépés UCI-jelölésű.

Minden hiba RFC 9457 szerinti ProblemDetails [18] formában, `application/problem+json` tartalomtípussal érkezik a kliensnek. A kivételeket egyetlen kivételkezelő alakítja át, és minden hibaválasz tartalmaz egy `traceId` és egy `correlationId` mezőt. A fő esetek a következők.

| Ok | Állapotkód |
|---|---|
| a validátor elutasítja a bemenetet | 400, mezőnkénti hibákkal |
| hibás JSON vagy rossz típusú paraméter, például nem UUID játszmaazonosító | 400 |
| hiányzó vagy érvénytelen identitásfejlécek, rossz felhasználónév vagy jelszó, véget ért munkamenet | 401 |
| tiltott hozzáférés | 403 |
| nem létező játszma vagy más felhasználók játszmája | 404, mindkét esetben ugyanazzal a szöveggel |
| foglalt felhasználónév vagy e-mail-cím | 409, a foglalt mezők megnevezésével |
| minden más hiba | 500, részletek nélkül |

A szolgáltatás a beállításait az `appsettings.json` fájlból és környezeti változókból olvassa. A kötelező beállításokat az alábbi táblázat sorolja fel. Ha valamelyik hiányzik vagy hibás, a szolgáltatás indításkor egy hibaüzenettel leáll, amely megnevezi a beállítást.

| Beállítás | Tartalma |
|---|---|
| `ConnectionStrings:Platform` | a PostgreSQL-adatbázis kapcsolati karakterlánca |
| `ConnectionStrings:RabbitMq` | a RabbitMQ AMQP URI-ja a szolgáltatás saját felhasználójával |
| `Jwt:SigningKeyPath` | az access tokeneket aláíró titkos kulcs PEM-fájljának útvonala |
| `ForwardedHeaders:KnownNetworks` | azok a hálózatok, amelyekről a továbbítási fejlécek elfogadhatók |

A naplózás a beépített `ILogger` segítségével történik. Fejlesztői módon kívül a konzolra JSON-formátumú sorok kerülnek, a hatókörökkel és UTC időbélyeggel. Az alapértelmezett szint az Information, az EF Core SQL-parancsai viszont csak hiba esetén kerülnek a naplóba. Az időtől függő logika egy `TimeProvider` példányt kap, így a tesztek a saját órájukkal futtathatják. A szolgáltatásnak két health check végpontja van. A `/health/live` csak azt jelzi, hogy a folyamat fut, a `/health/ready` pedig az adatbázist is ellenőrzi. Egyik sincs az `/api` alatt, így a gateway nem teszi elérhetővé őket.

A `GameFinishedConsumer` egyszerre egy üzenetet dolgoz fel a befejezett játszmák sorából. Egy játszmát csak az adatbázis-tranzakció véglegesítése után nyugtáz, egy már feldolgozott eseményt pedig változtatás nélkül nyugtáz, így az ismételt kézbesítés nem hoz létre második játszmát. Egy érvénytelen üzenet azonnal a hibás üzenetek sorába kerül. Átmeneti adatbázishiba esetén az üzenet visszakerül a sorba, és nem számít bele a kézbesítési korlátba. Ha a kapcsolat megszakad, vagy a RabbitMQ induláskor nem érhető el, a szolgáltatás rendszeresen újra kapcsolódik, és közben az API tovább működik.

#### 2.2.4 game-service (NestJS)

- **Célja:**  
  A `game-service` a platform valós idejű játékszervező mikroszolgáltatása. Feladata a folyamatban lévő mérkőzések teljes életciklusának kezelése: párosítás, lépésfogadás, szabályellenőrzés, sakkórák mérése, partik lezárása és az események aszinkron továbbítása.

- **Felelősségei:**
  - **Párosítás:** Valós idejű, FIFO elvű várósor kezelése két játékos véletlenszerű összekapcsolására.
  - **Valós idejű kommunikáció:** Alacsony késleltetésű kétirányú WebSocket kapcsolatok biztosítása Socket.IO segítségével (`/ws/game`).
  - **Munkamenet-kezelés:** Felhasználói szobák (`user:<userId>`) révén több fül/eszköz egyidejű szinkronizálása; felhasználónként szigorúan legfeljebb egy aktív mérkőzés vagy várakozás engedélyezett.
  - **Szabályellenőrzés:** A sakk szabályainak érvényesítése a `chess.js` könyvtárral (szabályos lépések, sáncolás, en passant, gyalogátváltoztatás, sakk, matt, döntetlenek).
  - **Sakkóra:** 10 perces gondolkodási idő játékosonként; valós idejű óraszámítás és határidő-ellenőrzés.
  - **AI mérkőzések:** Játszmák kiszolgálása a gép ellen az `engine-service` (Stockfish) szinkron REST hívásával.
  - **Eseményátadás:** Befejezett játszmák továbbítása RabbitMQ-n keresztül (Transactional Outbox mintával) a tartós tárolásért felelős `platform-service` felé.

- **Technológia és indoklás:**
  - **NestJS (TypeScript):** Moduláris, típusos keretrendszer beépített függőséginjektálással, kifejezetten alkalmas nagy egyidejűségű I/O műveletekre.
  - **Socket.IO:** Kizárólagos WebSocket transzport a minimális hálózati késleltetésért (az Envoy mögött a HTTP polling fallback le van tiltva).
  - **chess.js (1.4.0):** Megbízható, determinisztikus sakkmag; a frontenddel azonos logikát garantál.
  - **@redis/client:** A Redis hivatalos Node.js-kliense, amely az atomi Lua szkripteket is futtatja.

- **Belső felépítése:**
  - `src/game/`: A WebSocket gateway (`GameGateway`) és az üzleti folyamatok vezérlése (`joinQueue`, `leaveQueue`, `startBotGame`, `makeMove`, `resign`, `getState`).
  - `src/domain/`: Sakkszabályok, táblaállapot (FEN), lépések (UCI) és típusdefiníciók.
  - `src/redis/`: `RedisService`, a játékállapotok, státuszok, határidők és az outbox atomi Lua kezelése.
  - `src/engine/`: `EngineClient`, HTTP REST kliens az `engine-service` felé (15s timeout, 1 újrapróbálkozás).
  - `src/clock/`: `ClockService`, másodpercenként futó háttérfolyamat a lejárt sakkórák lezárására.
  - `src/outbox/`: `OutboxPublisher`, 1,5 másodpercenként továbbítja a befejezett meccseket a RabbitMQ felé.
  - `src/config/`: Környezeti változók típusos konfigurációja és validációja.

#### 2.2.5 engine-service (Python)

Az engine-service-t a game-service szinkron HTTP-szolgáltatásként használja: egy megadott FEN-állásból kiszámítja a gépi ellenfél következő lépését. Nem tárol játszmaállapotot, nem módosítja a játszmát és nem kommunikál közvetlenül a böngészővel; a visszakapott lépést a game-service ellenőrzi és alkalmazza.

A FastAPI kezeli a HTTP API-t, a Pydantic modellek validálják a kérést és a választ, az Uvicorn futtatja az alkalmazást. A python-chess ellenőrzi a FEN-t és kommunikál a Stockfish-sel annak szabványos UCI protokollján keresztül. A Stockfish a konténerben, külön folyamatként fut. A gépi ellenfél egyetlen rögzített erősséggel játszik: a keresési mélység alapértelmezése 10, a számítás legfeljebb 8,5 másodperc. Nehézségi fokozatok nincsenek.

```mermaid
flowchart LR
    game["game-service"] -->|"POST /moves: FEN, variant"| api["FastAPI<br/>Pydantic-validáció"]
    api --> position["FEN és állás ellenőrzése<br/>python-chess"]
    position -->|"UCI"| stockfish["Stockfish<br/>UCI-folyamat"]
    stockfish -->|"UCI-lépés"| api
    api -->|"JSON: move"| game
```

*Az engine-service lépéskérése*

A szolgáltatás Python 3.14-alapú, hivatalos Debian slim konténerképből épül, és nem root felhasználóként fut. A `GET /health` végpontot a Compose health checkje használja. Az alkalmazás a játszmaállapot szempontjából állapotmentes, ezért több példányra osztható, de a jelenlegi Compose egy példányt futtat. Egy példányban egy Stockfish-folyamat dolgozik, amely a kéréseket egymás után szolgálja ki; a várakozás legfeljebb egy másodperc, ezért a párhuzamos terhelés további motorpéldányokat vagy külön terheléselosztást igényel.

A megvalósítás az engine-service repó `engine_service` mappájában található. Az API szerződése az infra repó `contracts/engine-service.openapi.yaml` fájlja.

#### 2.2.6 PostgreSQL (relációs adatbázis)

Célja a rendszer hosszú távon megőrzendő adatainak tárolása. Ezek a felhasználói fiókok a jelszavak hashével, a munkamenetek a refresh tokenek hashével és a befejezett játszmák a lépéstörténetükkel.

Az adatbázis egyetlen használója a platform-service. Minden SQL-t használó szolgáltatás saját adatbázist és saját adatbázis-felhasználót kap, és csak a sajátjához fér hozzá, ez a database per service minta [19]. Jelenleg egy ilyen adatbázis van, a platform nevű, amelynek tulajdonosa az azonos nevű felhasználó. Hálózati szinten is csak a platform-service és a migrációit futtató konténer éri el a szervert. Szolgáltatások közötti SQL-lekérdezés nincs, egy ilyen igényt API-n vagy eseményen keresztül kell kiszolgálni.

A választott technológia a PostgreSQL 18 a hivatalos Alpine-alapú konténerképből, egyetlen példányban. Ingyenes és nyílt forráskódú, a hivatalos képe amd64 és arm64 architektúrán is fut, és kevés erőforrást igényel, ami a helyi futtatásnál számít, hiszen mellette a rendszer összes többi konténere is fut. Az EF Core támogatása kiforrott, az Npgsql szolgáltató [20] kiadásai követik az EF Core főverzióit, és az ASP.NET Core Identity is működik vele. A 18-as a döntés idején a legújabb stabil főverzió volt, és 2030 novemberéig kap javításokat [21]. Széles körben használt, a Stack Overflow 2025-ös felmérésében 55,6%-kal a leggyakrabban használt adatbázis [22], így sok hozzá a dokumentáció és a példa. A replikáció és a particionálás a későbbi skálázást is lehetővé teszi.

Az elvetett alternatívák közül a Microsoft SQL Servernek saját EF Core szolgáltatója van, de nem nyílt forráskódú, az ingyenes Express kiadása erősen korlátozott, és a konténere csak x86-64 architektúrán támogatott. A MySQL és a MariaDB legelterjedtebb EF Core szolgáltatója a döntés idején még csak az EF Core 9-et támogatta. A MongoDB egy befejezett játszmát dokumentumként is jól tárolna, de az ASP.NET Core Identity relációs modellt használ, és a szerver licence az OSI szerint nem nyílt forráskódú.

A konfigurációja a következő.

- Az adatok a postgres-data nevű Docker-kötetben vannak, így a konténer újralétrehozása után is megmaradnak.
- Egy üres adatkönyvtár első indításakor a `postgres/init/create-platform-database.sql` szkript létrehozza a platform-service adatbázisát és felhasználóját, majd megvonja a többi felhasználótól a kapcsolódás jogát. A szuperfelhasználó és a platform-service jelszava a `POSTGRES_ADMIN_PASSWORD` és a `POSTGRES_PLATFORM_PASSWORD` környezeti változóból jön.
- A migrációkat a platform-service képében lévő migrációs csomag futtatja egy egyszer lefutó konténerben, mielőtt a szolgáltatás elindul. A Microsoft is azt javasolja, hogy az EF Core migrációi a telepítés egy lépéseként fussanak, ne minden példány indulásakor [23]. Így több példány esetén is egyszer futnak le, és maga a szolgáltatás akkor is elindul, ha az adatbázis éppen nem érhető el.
- A health check a `pg_isready` paranccsal kérdezi a szervert a konténeren belül.
- A platform-service a `ConnectionStrings__Platform` környezeti változóból kapja a kapcsolati karakterláncot, amelyet a Compose állít be.
- Fejlesztéshez a szerver a 127.0.0.1:5432 címen is elérhető, így a gépen futó platform-service és az adatbázis-kezelő eszközök is ugyanahhoz az adatbázishoz kapcsolódhatnak. Ezt a címet csak ugyanaz a gép éri el.

A platform-service-nek csak egy kapcsolati karakterláncra van szüksége, ezért egy menedzselt PostgreSQL-szolgáltatással, például az Azure Database for PostgreSQL Flexible Serverrel is kódváltozás nélkül működne. Ekkor az inicializáló szkript helyett a telepítésnek kellene létrehoznia az adatbázist és a felhasználót.

#### 2.2.7 Redis (a futó játszmák tárolója)

- **Célja:**  
  A platform ultra-alacsony késleltetésű, memóriában futó kulcs-érték adattára a futó mérkőzések, sakkóra-határidők, játékos-státuszok, párosítási várósor és a tranzakciós outbox események tárolására.

- **Felelősségei:**
  - **Gyors állapotkiszolgálás:** Valós idejű játékmenet támogatása ezredmásodperc alatti válaszidővel.
  - **Állapotmentesség biztosítása:** A `game-service` processzei nem tárolnak játszmaállapotot, így bármely példány hozzáférhet bármely játszmához.
  - **Atomi műveletvégrehajtás:** Összetett állapotátmenetek (lépés, óralevonás, zárás, outboxba írás) végrehajtása zárolásmentes Lua szkriptekkel.
  - **Outbox puffer:** Befejezett partik átmeneti tárolása a megerősített RabbitMQ feladásig.

- **Ki használja:**  
  Kizárólag a `game-service` éri el a dedikált `redis` Docker-hálózaton keresztül.

- **Miért ezt választottuk és elvetett alternatívák:**
  - **Redis:** Memóriában tárol, és támogatja az atomi Lua szkripteket és a komplex adatstruktúrákat (Sorted Set órahatáridőkhöz).
  - *Elvetett alternatíva – Node.js belső memória:* Ellehetetlenítené a horizontális skálázást, és konténer-újrainduláskor az összes futó parti elveszne.
  - *Elvetett alternatíva – PostgreSQL:* A folyamatos másodpercenkénti óra- és lépésfrissítések lemezre írása és sorzárolása túlterhelné a relációs adatbázist.

- **Konfiguráció és megbízhatóság:**
  - **Kép:** `redis:8.8-alpine`.
  - **Tartósság:** AOF (`appendonly yes`) perzisztencia dedikált köteten (`redis-data:/data`), így újrainduláskor a partik és az outbox események helyreállnak.
  - **Biztonság (ACL):** A jelszó nélküli `default` felhasználó tiltva (`--user default off`); a `game-service` felhasználó nem ér el adminisztratív és veszélyes parancsokat (`+@all -@admin -@dangerous`).
  - **Éles környezet:** Konténerként fut a közös Azure VM-en, elkerülve a drága menedzselt felhős szolgáltatásokat.

- **Megjelenés a kódban:**  
  A `game-service/src/redis/redis.service.ts` (`RedisService`) kezeli a kapcsolatot a `@redis/client` csomagon keresztül. Integrációs tesztjei valós konténer ellen futnak (Testcontainers).

#### 2.2.8 RabbitMQ (üzenetközvetítő)

- **Célja:**  
  A mikroszolgáltatások közötti megbízható, aszinkron üzenetbróker. Célja a befejezett játszmák laza csatolású, garantált átadása a `game-service` és a perzisztenciát végző `platform-service` között.

- **Felelősségei:**
  - **Szétcsatolás (Decoupling):** A `game-service` azonnal lezárhatja a partit, függetlenül attól, hogy a `platform-service` épp elérhető-e.
  - **Kézbesítési garancia (At-Least-Once):** Garantálja, hogy egyetlen befejezett parti sem vész el hálózati kiesés vagy újraindulás esetén sem.
  - **Útválasztás (Routing):** Rugalmas topic exchange alapú eseményelosztás.

- **Ki használja:**  
  A `game-service` publikálja a partikat, a `platform-service` fogyasztja őket a belső `rabbitmq` hálózaton.

- **Miért ezt választottuk és elvetett alternatívák:**
  - **RabbitMQ:** Kiforrott üzenetsor beépített menedzsment felülettel és replikált naplózású Quorum Queue mechanizmussal.
  - *Elvetett alternatíva – Szinkron REST hívás:* Szoros csatolást hozna létre; a `platform-service` hibája vagy lassulása blokkolná a játszma lezárását.
  - *Elvetett alternatíva – Apache Kafka:* Feleslegesen komplex és erőforrásigényes; visszajátszható eseménystreamek helyett csak megbízható feladatra van szükség.
  - *Elvetett alternatíva – Redis Streams:* A hibás üzenetek sorát (DLQ) és a kézbesítési korlátot kézzel kellene megvalósítani, és sértené az adatbázis-per-szolgáltatás elvet.

- **Sorok és kézbesítési mechanizmus:**
  - **Exchange & Sor:** `game.events` (tartós topic exchange, `game.finished` kulcs) ➔ `platform.game-finished` (tartós Quorum Queue).
  - **Kézbesítési garanciák:**
    - *Feladó:* *Publisher Confirms* és `mandatory` flag; az esemény csak a bróker sikeres lemezre mentése után törlődik az outboxból.
    - *Fogyasztó:* Manuális nyugtázás (*manual ack*), kizárólag a sikeres PostgreSQL tranzakció (commit) után.
    - *Idempotencia:* Az esemény UUID-ja alapján a fogyasztó kiszűri az újrapróbálkozásokból adódó duplikátumokat.
    - *Hibakezelés (Dead-Letter):* 20 sikertelen próbálkozás után a policy automatikusan a `platform.game-finished.dlx` dead-letter exchange-re irányítja az üzenetet.

- **Konfiguráció és jogosultságok:**
  - **Kép és portok:** `rabbitmq:4.4-management-alpine` (belső AMQP: 5672, menedzsment: 15672).
  - **Jogosultságok:** Névtér-szeparáció: `game-service` csak `game.*` erőforrásokat, a `platform-service` csak `platform.*` erőforrásokat és a `game.events` olvasását éri el.
  - **Éles környezet:** Konténerként fut a virtuális gépen, perzisztens kötettel (`rabbitmq-data:/var/lib/rabbitmq`).

- **Megjelenés a kódban:**  
  Feladói oldalon az `OutboxPublisher` (`amqplib`), fogadói oldalon a `platform-service` háttér-fogyasztója (`GameFinishedConsumer`) valósítja meg. Konfiguráció: `infra/rabbitmq/rabbitmq.conf` és `definitions.json`.

### 2.3 Szolgáltatások közötti kommunikáció és interfészek

Ez a fejezet azt írja le, hogy a rendszer komponensei milyen interfészeken és milyen protokollokon kommunikálnak egymással.

| Kezdeményező | Fogadó | Protokoll | Mód | Tartalom |
|---|---|---|---|---|
| böngésző | frontend, az Envoyon keresztül | HTTPS | szinkron | a React alkalmazás statikus fájljai |
| böngésző | platform-service, az Envoyon keresztül | REST, JSON, HTTPS-en | szinkron | fiókkezelés, munkamenetek, játszmaelőzmények |
| böngésző | game-service, az Envoyon keresztül | Socket.IO, WSS-en | kétirányú, aszinkron események nyugtázással | párosítás, élő játszma |
| game-service | engine-service | REST, JSON, HTTP-n | szinkron | a gépi ellenfél lépése |
| game-service | platform-service, a RabbitMQ-n keresztül | AMQP 0.9.1 | aszinkron | a befejezett játszmák |
| game-service | Redis | RESP | szinkron | a futó játszmák állapota, a párosítási sor és a még el nem küldött események |
| platform-service | PostgreSQL | a PostgreSQL saját protokollja | szinkron | felhasználók, munkamenetek, játszmaelőzmények |

A böngészőből érkező minden kapcsolat az API gatewayen keresztül megy. A szolgáltatások egymást a Docker Compose szolgáltatásnevén érik el, így külön szolgáltatásfelderítésre nincs szükség. A platform-service-nek nincs belső végpontja, a játszmákat csak a RabbitMQ-n keresztül kapja meg, így nem kell olyan hívót hitelesítenie, amely nem a gatewayen keresztül érkezik.

#### 2.3.1 Szerződések

A szolgáltatások három nyelven készülnek, és párhuzamosan fejlesztettük őket, ezért az interfészeiket szerződésalapon, design-first módon készítettük.

| Szerződés | Interfész | Szolgáltató | Fogyasztó |
|---|---|---|---|
| `platform-service.openapi.yaml` | REST API az `/api` alatt | platform-service | frontend |
| `game-service.asyncapi.yaml` | Socket.IO-események a `/ws/game` útvonalon | game-service | frontend |
| `engine-service.openapi.yaml` | a gépi lépés kérése | engine-service | game-service |
| `game-events.asyncapi.yaml` | események a RabbitMQ-n | game-service | platform-service |
| `shared-schemas.yaml` | a több szerződésben használt sémák | | |

A HTTP API-kat OpenAPI 3.1 [24], a Socket.IO-eseményeket és a RabbitMQ-üzeneteket AsyncAPI 3.1 [25] formátumban írtuk le. A sémák csak a JSON Schema azon kulcsszavait használják, amelyeket mindkét formátum ismer, így mindkettő hivatkozhat a közös sémafájlra. Az AsyncAPI-nak nincs Socket.IO-kötése, ezért a game-service szerződésében egy kliensesemény fogadó műveletként, egy szerveresemény küldő műveletként szerepel, egy esemény nyugtája pedig a művelet válasza. Minden szerződést a Redocly CLI [26] ellenőriz rögzített verzióval, `npx`-en keresztül, így a parancs minden fejlesztő gépén ugyanúgy fut.

Minden szerződés szemantikus verziót kap. Egy opcionális mező, esemény, végpont vagy felsorolásérték hozzáadása kompatibilis változás, mert az olvasó figyelmen kívül hagyja az ismeretlen mezőket, és hiba nélkül kezeli egy felsorolás ismeretlen értékét, ahogy a tolerant reader minta [27] javasolja. Minden kéréshez, válaszhoz és üzenethez tartozik példa a szerződésben. A szerződések közös adatkonvenciókat követnek, így ugyanaz a játszma ugyanúgy néz ki a Socket.IO-eseményekben, a RabbitMQ-üzenetben és a játszmaelőzmények API-jában. A mezők nevei camelCase formájúak, az időpontok RFC 3339 [28] szerinti UTC-időbélyegek, az időtartamok ezredmásodpercben értendők, az állást FEN-jelölés [29], a lépést pedig UCI-jelölés [30] írja le, például `e2e4`.

#### 2.3.2 A platform-service REST API-ja

Célja, hogy a webes kliens elérje a fiókkezelést és a befejezett játszmákat. Egyetlen fogyasztója a frontend, ami a gatewayen keresztül, JSON-ban hívja.

| Végpont | Leírás | Access token |
|---|---|---|
| `POST /api/auth/register` | regisztráció felhasználónévvel, e-mail-címmel és jelszóval, utána a felhasználó be is van jelentkezve | nem kell |
| `POST /api/auth/login` | bejelentkezés felhasználónévvel és jelszóval | nem kell |
| `POST /api/auth/refresh` | a refresh token cseréje és új access token kiadása | nem kell |
| `POST /api/auth/logout` | a munkamenet visszavonása és a cookie-k törlése | nem kell |
| `GET /api/users/me` | a bejelentkezett felhasználó azonosítója és neve | kötelező |
| `GET /api/games` | a felhasználó befejezett játszmái lapozva, a legújabbal kezdve | kötelező |
| `GET /api/games/{gameId}` | egy befejezett játszma a lépéseivel | kötelező |

A bejelentkezés, a regisztráció és a frissítés a tokeneket HttpOnly cookie-ban adja vissza. Ezekből a kliens nem tudja kiolvasni a felhasználót, ezért egy oldal betöltésekor a `GET /api/users/me` végpontról kérdezi le.

A `GET /api/games` a `page` és a `pageSize` paramétert fogadja, egy oldalon alapértelmezetten 20, legfeljebb 100 játszma van. A válasz az oldal játszmáit, a lapozás adatait és a játszmák teljes számát tartalmazza.

```json
{
  "items": [
    {
      "id": "0193c2bf-0a1b-7c2d-9e3f-4a5b6c7d8e9f",
      "variant": "standard",
      "white": { "kind": "user", "userId": "0193c2b4-7d3e-7c2a-9f1e-3b5a6c7d8e9f", "name": "alice" },
      "black": { "kind": "user", "userId": "0193c2b5-1f2e-7d3c-8b4a-5c6d7e8f9a0b", "name": "bob" },
      "result": "whiteWon",
      "reason": "checkmate",
      "startedAt": "2026-11-20T14:01:40.120Z",
      "endedAt": "2026-11-20T14:03:12.345Z"
    }
  ],
  "page": 1,
  "pageSize": 20,
  "totalCount": 1
}
```

*Egy oldal a játszmaelőzményekből, a `GET /api/games` válasza*

#### 2.3.3 A game-service Socket.IO-eseményei

Célja, hogy a kliens és a game-service valós időben, mindkét irányban küldhessen eseményeket egy élő játszma alatt. A szerver azonnal továbbítja az ellenfél lépését, a gépi lépést és a játszma végét, a kliensnek nem kell rendszeresen lekérdeznie az állapotot. A kliens a Socket.IO 4 [31] klienst használja az alapértelmezett névtérrel, a `/ws/game` útvonalon és csak WebSocket-átvitellel. Az access tokent a böngésző a kézfogáskor a cookie-ban küldi, és a gateway ellenőrzi.

Minden esemény egyetlen JSON-objektumot visz. A kliens minden eseményét nyugtázást kérve küldi, és a nyugta vagy sikeres, vagy egy hibakóddal együtt elutasító.

A kliens eseményei a következők.

| Esemény | Tartalom | Hatása | Lehetséges hibakódok |
|---|---|---|---|
| `joinQueue` | üres | a felhasználó beáll a párosítási sorba, és ha van ellenfél, mindkettőjük `gameStarted` eseményt kap | `alreadyInQueue`, `alreadyInGame` |
| `leaveQueue` | üres | a felhasználó kilép a sorból | `notInQueue` |
| `startBotGame` | üres | azonnal elindul egy játszma a gépi ellenfél ellen | `alreadyInQueue`, `alreadyInGame` |
| `makeMove` | a játszma azonosítója és a lépés UCI-jelöléssel | a game-service ellenőrzi és végrehajtja a lépést | `gameNotFound`, `notYourTurn`, `illegalMove` |
| `resign` | a játszma azonosítója | a felhasználó feladja a játszmát | `gameNotFound` |
| `getState` | üres | a nyugta megmondja, hogy a felhasználó vár-e a sorban, és visszaadja a folyamatban lévő játszmáját | |

A szerver eseményei a következők.

| Esemény | Mikor érkezik | Tartalom |
|---|---|---|
| `gameStarted` | egy új játszma kezdetekor | a játszma azonosítója, a két játékos, az időkontroll, a kezdés ideje, a lépések, az állás FEN-ben és a sakkóra |
| `moveMade` | minden elfogadott lépés után, a gépi lépéseket is beleértve | a játszma azonosítója, a lépés, az új állás FEN-ben és a sakkóra |
| `gameEnded` | a játszma végén | a játszma azonosítója, az eredmény, a játszma végének oka és a sakkóra |

Egy felhasználónak több kapcsolata is lehet, például több böngészőfülön. A szerver eseményei a felhasználó minden kapcsolatára megérkeznek, a lépést küldő kapcsolatot is beleértve, és a felhasználó bármelyik kapcsolatáról léphet. Ha egy lépés vetett véget a játszmának, a `moveMade` a `gameEnded` előtt érkezik. Egy esemény nyugtája és az általa kiváltott szerveresemény tetszőleges sorrendben érkezhet.

```json
{
  "gameId": "0193c2bf-0a1b-7c2d-9e3f-4a5b6c7d8e9f",
  "move": "e7e5",
  "fen": "rnbqkbnr/pppp1ppp/8/4p3/4P3/8/PPPP1PPP/RNBQKBNR w KQkq - 0 2",
  "clock": { "whiteMs": 596210, "blackMs": 581950, "running": "white" }
}
```

*Egy `moveMade` esemény tartalma*

#### 2.3.4 Az engine-service HTTP API-ja

Célja, hogy a game-service megkapja a gépi ellenfél lépését egy adott állásra. Egyetlen végpontja a `POST /moves`, amely az állást FEN-ben és opcionálisan a játékváltozatot kapja, és a lépést UCI-jelöléssel adja vissza.

```json
{ "fen": "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR b KQkq - 0 1", "variant": "standard" }
```

```json
{ "move": "e7e5" }
```

*A `POST /moves` kérése és válasza*

A hívás szinkron, mert a játszma a gépi lépés nélkül nem folytatódhat. A szerződés szerint a válasz 10 másodpercen belül megérkezik. Ugyanaz az állás bármikor újra lekérdezhető, így a hívó egy sikertelen kérést biztonságosan megismételhet, és a game-service ezt egyszer meg is teszi.

A 400-as válasz hibás kérést vagy szabálytalan állást, a 422-es azt jelzi, hogy a soron következő félnek nincs szabályos lépése, vagy a játékváltozat nem támogatott. Ezekre ugyanaz a kérés ugyanazt a választ kapná, ezért nem érdemes megismételni őket. Az 500-as válasz a motor hibáját jelzi. Ha az ismételt kérés is sikertelen, a játszma megszakad.

Az API-nak nincs hitelesítése, és nem olvassa az identitásfejléceket. Az engine-service egy belső Docker-hálózaton van, amelyen csak a game-service éri el, a gatewaynek pedig nincs felé útvonala.

#### 2.3.5 A befejezett játszma eseménye

Célja, hogy a game-service minden befejezett játszmát átadjon a platform-service-nek akkor is, ha az éppen nem fut. Az esemény a `game.events` topic exchange-re kerül `game.finished` routing key-jel, és a platform-service a saját `platform.game-finished` sorából fogadja. A gépi ellenfél elleni és a megszakadt játszmák is eseményt kapnak.

Az esemény egy közös borítékban utazik, amely az esemény azonosítójából, a verziót is tartalmazó típusából, a küldőből és az időpontból áll, a `data` mezőben pedig maga a befejezett játszma van a teljes lépéslistával.

```json
{
  "id": "0193c2c0-1a2b-7c3d-8e4f-5a6b7c8d9e0f",
  "type": "game.finished.v1",
  "source": "game-service",
  "time": "2026-11-20T14:03:12.345Z",
  "data": {
    "gameId": "0193c2bf-0a1b-7c2d-9e3f-4a5b6c7d8e9f",
    "variant": "standard",
    "white": { "kind": "user", "userId": "0193c2b4-7d3e-7c2a-9f1e-3b5a6c7d8e9f", "name": "alice" },
    "black": { "kind": "user", "userId": "0193c2b5-1f2e-7d3c-8b4a-5c6d7e8f9a0b", "name": "bob" },
    "result": "whiteWon",
    "reason": "checkmate",
    "moves": ["e2e4", "e7e5", "d1h5", "b8c6", "f1c4", "g8f6", "h5f7"],
    "timeControl": { "initialMs": 600000 },
    "startedAt": "2026-11-20T14:01:40.120Z",
    "endedAt": "2026-11-20T14:03:12.345Z"
  }
}
```

*Egy `game.finished.v1` esemény, amelyben a világos mattal nyert*

### 2.4 Telepítési diagram

Ez a fejezet a rendszer fizikai nézetét mutatja be, vagyis azt, hogy az egyes komponensek hol futnak, és hálózati szinten mit érnek el. A szolgáltatások mindenhol konténerként futnak. A diagramok nyilai csak azt mutatják, melyik konténer melyiket éri el.

#### 2.4.1 Helyi futtatás (Docker Compose)

A teljes rendszert az infra repó `compose.yaml` fájlja írja le egyetlen Docker Compose projektként. Minden komponens egy konténer a saját képéből. A négy alkalmazáskomponens képe a GitHub Container Registryben van, a címkéjét az `.env` fájl adja meg, a gateway és az adattárolók pedig a hivatalos képekből futnak.

| Konténer | Kép | Port a konténerben |
|---|---|---|
| envoy | `envoyproxy/envoy:v1.40-latest` | 8443 |
| frontend | `ghcr.io/szoftarch-chess-platform/frontend` | 8080 |
| platform-service | `ghcr.io/szoftarch-chess-platform/platform-service` | 8080 |
| platform-migrations | a platform-service képe, a migrációs csomag a belépési pontja | nincs, egyszer fut le |
| game-service | `ghcr.io/szoftarch-chess-platform/game-service` | 3001 |
| engine-service | `ghcr.io/szoftarch-chess-platform/engine-service` | 8000 |
| postgres | `postgres:18-alpine` | 5432 |
| redis | `redis:8.8-alpine` | 6379 |
| rabbitmq | `rabbitmq:4.4-management-alpine` | 5672 és a webes felügyeleti felület 15672 |

A konténereket, a Docker-hálózatokat és a köteteket az alábbi ábra mutatja. A böngészőn kívül minden a Docker-gazdagépen fut, és a keretek egy-egy Docker-hálózatot jelölnek. Az adattárolók és az engine-service a saját hálózatukon vannak, és azok a szolgáltatások, amelyek nyila egy ilyen keretbe mutat, maguk is csatlakoznak az adott hálózathoz.

```mermaid
flowchart LR
    browser(["Böngésző"])
    port["a gazdagép 8443-as portja<br/>GATEWAY_PORT"]

    subgraph defnet["default hálózat"]
        envoy["envoy"]
        frontend["frontend"]
        platform["platform-service"]
        game["game-service"]
    end

    subgraph pgnet["postgres hálózat"]
        migrations["platform-migrations<br/>egyszer fut le"]
        postgres[("postgres")]
    end

    subgraph mqnet["rabbitmq hálózat"]
        rabbitmq[["rabbitmq"]]
    end

    subgraph redisnet["redis hálózat"]
        redis[("redis")]
    end

    subgraph enginenet["engine hálózat, belső"]
        engine["engine-service"]
    end

    pgdata[("postgres-data<br/>kötet")]
    mqdata[("rabbitmq-data<br/>kötet")]
    redisdata[("redis-data<br/>kötet")]

    browser -->|"HTTPS, WSS"| port --> envoy
    envoy --> frontend
    envoy --> platform
    envoy --> game
    platform --> postgres
    migrations --> postgres
    platform --> rabbitmq
    game --> rabbitmq
    game --> redis
    game --> engine
    postgres --- pgdata
    rabbitmq --- mqdata
    redis --- redisdata
```

*A Compose projekt konténerei, hálózatai és kötetei*

A gazdagépen csak a gateway nyit portot. A `GATEWAY_PORT` változóban megadott port, alapértelmezés szerint a 8443-as, a gateway konténerére mutat, így a rendszer helyben a https://localhost:8443 címen érhető el. A 8443-as port nem ütközik egy gépen már futó webszerverrel, és a rootless Docker is meg tudja nyitni, amely az 1024 alatti portokat alapértelmezés szerint nem.

A konténerek csak azokhoz a Docker-hálózatokhoz csatlakoznak, amelyekre szükségük van [32].

| Hálózat | Tagjai | Belső |
|---|---|---|
| default | envoy, frontend, platform-service, game-service | nem |
| postgres | postgres, platform-service, platform-migrations | nem |
| rabbitmq | rabbitmq, platform-service, game-service | nem |
| redis | redis, game-service | nem |
| engine | engine-service, game-service | igen |

A szétválasztás a legkisebb jogosultság elvét követi. A peremen álló gateway és a frontend egyik adattárolót sem éri el, így egy hiba bennük nem teszi elérhetővé az adatokat. Egy adattárolót csak az azt használó szolgáltatások érnek el, így a szolgáltatásonkénti adatbázis elve hálózati szinten is érvényesül. Az engine-service egy belső hálózaton van, amelyből nincs kijárat a külvilág felé, és csak a game-service éri el. Az adattárolók hálózatai azért nem belsők, mert belső hálózatról a fejlesztői Compose fájl nem tudna portot megnyitni.

Az adattárolók az adataikat névvel ellátott Docker-kötetekben tartják, így azok a konténerek újralétrehozása után is megmaradnak. A konfigurációs fájlokat és a kulcsokat a Compose csak olvashatóan csatolja az infra repóból.

| Konténer | Csatolás | Tartalom |
|---|---|---|
| postgres | postgres-data kötet | az adatbázis adatai |
| postgres | `postgres/init` | az adatbázist és a felhasználót létrehozó szkript |
| redis | redis-data kötet | a futó játszmák és a még el nem küldött események |
| rabbitmq | rabbitmq-data kötet | a sorok, az üzenetek és a felhasználók |
| rabbitmq | `rabbitmq/rabbitmq.conf` és `rabbitmq/definitions.json` | a felhasználók, a jogosultságok és a sorok házirendjei |
| envoy | `envoy/envoy.yaml`, `secrets/tls` és `secrets/jwt/jwks.json` | a konfiguráció, a TLS-tanúsítvány és a tokenek nyilvános kulcsa |
| platform-service | `secrets/jwt/private-key.pem` | az access tokeneket aláíró titkos kulcs, csak ez a konténer kapja meg |

A `secrets` mappa nincs verziókezelés alatt, a tartalmát a fejlesztői beállító szkript hozza létre.

A Compose egy konténert csak akkor indít el, amikor azok a konténerek, amelyektől függ, már egészségesek. Az indulási sorrendet az alábbi ábra mutatja.

```mermaid
flowchart LR
    envoy["envoy"]
    frontend["frontend"]
    platform["platform-service"]
    game["game-service"]
    migrations["platform-migrations"]
    engine["engine-service"]
    postgres[("postgres")]
    rabbitmq[["rabbitmq"]]
    redis[("redis")]

    envoy --> frontend
    envoy --> platform
    envoy --> game
    platform -->|"sikeresen lefutott"| migrations
    platform --> postgres
    platform --> rabbitmq
    migrations --> postgres
    game --> rabbitmq
    game --> redis
    game --> engine
```

*Az indulási sorrend. A nyíl a várakozó konténertől indul, és arra mutat, amelyet megvár. A felirat nélküli nyíl az egészséges állapotot várja meg.*

Elsőként az adattárolók, az engine-service és a frontend indulnak el. A platform-migrations konténer megvárja, hogy a PostgreSQL egészséges legyen, lefuttatja a hiányzó migrációkat, majd kilép. A platform-service csak ennek sikeres lefutása után indul el, a game-service pedig akkor, amikor a Redis, a RabbitMQ és az engine-service egészséges. Utoljára a gateway indul el, amikor a mögötte lévő három szolgáltatás egészséges, így már az első kérést is ki tudja szolgálni.

Minden konténernek van health checkje [33], amely a konténeren belül fut.

| Konténer | Az ellenőrzés |
|---|---|
| envoy | a bash egy TCP-kapcsolaton lekéri az adminisztrációs felület `/ready` végpontját, mert a képben nincs curl és wget |
| frontend | a `wget` lekéri a kezdőoldalt |
| platform-service | a kép saját health probe programja lekéri a `/health/ready` végpontot, amely az adatbázist is ellenőrzi |
| game-service | a `wget` lekéri a `/health` végpontot |
| engine-service | egy Python-parancs lekéri a `/health` végpontot |
| postgres | a `pg_isready` a konténeren belül, így csak az inicializáló szkriptek után sikeres |
| redis | a `redis-cli` a game-service felhasználójával küld egy `PING` parancsot |
| rabbitmq | az `nc` ellenőrzi, hogy az AMQP port fogad-e kapcsolatot |

Indulás közben a Docker 2 másodpercenként ellenőriz, így a Compose azonnal észreveszi, ha egy konténer egészséges lett, utána pedig 30 másodpercenként. Egy ellenőrzés legfeljebb 5 másodpercig tarthat, és három egymás utáni sikertelen ellenőrzés után a konténer egészségtelennek számít.

A `.env` fájl `COMPOSE_FILE` változója adja meg, hogy a `docker compose` parancsok melyik Compose fájlokat töltsék be. Alapértelmezés szerint ez a `compose.yaml` és a fejlesztői `compose.dev.yaml`. A fejlesztői fájl a szolgáltatások képét a szomszédos mappákba klónozott repókból építi, és megnyit néhány portot a 127.0.0.1 címen, amelyet csak a saját gép ér el.

| Cím | Szolgáltatás |
|---|---|
| 127.0.0.1:5432 | PostgreSQL |
| 127.0.0.1:5672 | a RabbitMQ AMQP portja |
| 127.0.0.1:15672 | a RabbitMQ webes felügyeleti felülete |
| 127.0.0.1:6379 | Redis |
| 127.0.0.1:8000 | engine-service |

#### 2.4.2 Éles környezet (Azure)

A rendszer éles környezete a Microsoft Azure felhőben (*Sweden Central* régió) üzemel egyetlen dedikált `Standard_B2als_v2` Linux virtuális gépen. A kialakítás fő szempontja az **egyszerű, gyors és költséghatékony** megvalósítás volt a 100 USD-s *Azure for Students* hallgatói keretből. Az éles környezet ugyanazt a `compose.yaml` fájlt használja, mint a helyi futtatás.

Nyilvános végpont: `https://chess7ed.swedencentral.cloudapp.azure.com`

##### Telepítési topológia

Az alábbi ábra a virtuális gép hálózati elérését és a rajta futó konténereket mutatja.

```mermaid
flowchart TD
    client(["Böngésző"])
    pip["Nyilvános IP-cím és DNS-név"]
    nsg["Hálózati biztonsági csoport<br/>bejövő 443 és 22"]

    subgraph vm["Standard_B2als_v2 virtuális gép, Docker Compose"]
        envoy["envoy"]
        frontend["frontend"]
        platform["platform-service"]
        game["game-service"]
        engine["engine-service"]
        postgres[("postgres")]
        redis[("redis")]
        rabbitmq[["rabbitmq"]]
        volpg[("postgres-data")]
        volredis[("redis-data")]
        volmq[("rabbitmq-data")]
    end

    client -->|"HTTPS, 443"| pip --> nsg -->|"TCP, 443"| envoy
    envoy --> frontend
    envoy --> platform
    envoy --> game
    game --> engine
    game --> redis
    game --> rabbitmq
    rabbitmq --> platform
    platform --> postgres
    postgres -.- volpg
    redis -.- volredis
    rabbitmq -.- volmq
```

*Az éles környezet az Azure Sweden Central régiójában, az rg-chess-platform erőforráscsoportban*

##### Architekturális döntések

1. **Futtatókörnyezet (Azure VM + Docker Compose):**
   - **Választás:** Egyetlen `Standard_B2als_v2` Linux VM Docker Compose-zal.
   - **Indoklás:** A menedzselt konténerplatformok (AKS, Container Apps) csomóponti díjai és külső SMB tárai gyorsan felemésztenék a 100 dolláros keretet; a B-sorozatú VM-en viszont a lokális `compose.yaml` módosítás nélkül, zéró többletköltséggel fut.

2. **Konténerkép-nyilvántartás (Registry):**
   - **Választás:** GitHub Container Registry (`ghcr.io/szoftarch-chess-platform/*:1.0.0`).
   - **Indoklás:** Nyilvános csomagok esetén ingyenes, a meglévő GitHub környezethez kapcsolódik, elkerülve az Azure Container Registry (ACR) havi fix díját és jogosultságkezelését.

3. **Adattárolók és üzenetsor (Helyi konténerek):**
   - **Választás:** Konténerizált PostgreSQL, Redis és RabbitMQ helyi SSD kötetekkel (`postgres-data`, `redis-data`, `rabbitmq-data`).
   - **Indoklás:** A menedzselt Azure PaaS adatbázisok havi 15-25 dolláros tételei néhány hónap alatt kimerítenék a keretet; a helyi konténerek zéró többletköltséggel, minimális késleltetéssel futnak.

4. **API Gateway és Ingress:**
   - **Választás:** Envoy Proxy konténerként a 443-as porton.
   - **Indoklás:** Kiváltja a költséges Azure Application Gateway-t; közvetlenül támogatja a projekt egyedi WebSocket és JWT konfigurációját.

5. **Frontend kiszolgálás:**
   - **Választás:** Statikus React bundle Nginx konténerből az Envoy mögött.
   - **Indoklás:** Azonos domain alatt fut az API-val, így elkerülhetők a külön szolgáltatások (pl. Static Web Apps) és a bonyolult cross-origin (CORS/cookie) konfigurációk.

### 2.5 Hitelesítés és biztonság

A hitelesítés célja, hogy csak bejelentkezett felhasználó érhesse el a védett API-kat és a saját élő játszmáját, miközben a böngészőben a tokenek JavaScriptből nem olvashatók. A tokeneket a platform-service állítja ki, a védett kérésekben pedig az Envoy gateway ellenőrzi őket. A platform-service és a game-service az így hitelesített felhasználó azonosítóját a gateway által beállított fejlécekből kapja. A rendszer a specifikáció Biztonság követelményét, vagyis a jelszavak biztonságos tárolását, a kliens- és szerveroldali bemenet-ellenőrzést, az SQL injection elleni védelmet és a HTTPS/WSS használatát az alábbi módon valósítja meg.

#### 2.5.1 Bejelentkezés és tokenek

Regisztrációkor vagy sikeres bejelentkezéskor a platform-service két tokent ad ki. Az access token egy ES256-tal aláírt JWT: a `sub` claim a felhasználó UUID v7 azonosítója, a `preferred_username` a felhasználóneve, az `iss` értéke `platform-service`, az `aud` értéke `chess-platform`, továbbá `iat` és `exp` időbélyeget tartalmaz. Érvényessége 15 perc.

A második token egy 32 kriptográfiailag véletlen bájtból képzett, átlátszatlan refresh token. Hét napig érvényes, és a platform-service csak az SHA-256 hashét tárolja PostgreSQL-ben. Frissítéskor a szolgáltatás új refresh tokent ad ki és érvényteleníti az előzőt; az új token saját hét napos érvényességet kap, így az aktív munkamenet folyamatosan meghosszabbodik. A legfeljebb 10 másodperce lecserélt tokennel érkező párhuzamos vagy ismételt frissítést a szolgáltatás még elfogadja, hogy egy elveszett válasz ne léptesse ki a felhasználót. A régebben lecserélt token ismételt használata a teljes munkamenet visszavonását eredményezi.

| Cookie | Tartalom | Biztonsági beállítások | Útvonal |
|---|---|---|---|
| `__Host-access-token` | 15 perces access token | `HttpOnly`, `Secure`, `SameSite=Strict`, `Path=/`, `Domain` nélkül | minden kérés, a WebSocket-kézfogás is |
| `__Secure-refresh-token` | 7 napos refresh token | `HttpOnly`, `Secure`, `SameSite=Strict` | csak `/api/auth` |

A `HttpOnly` miatt a kliensoldali JavaScript nem tudja kiolvasni a tokeneket; a böngésző automatikusan küldi őket. A `Secure` csak HTTPS-en engedi a cookie-k küldését. A frontend a Web Locks API-val böngészőfülek között is sorosítja a frissítést. Ha egy védett REST-kérés vagy WebSocket-kapcsolat access tokenje lejárt, a kliens egyszer frissít, majd megismétli a kérést vagy újranyitja a kapcsolatot. Sikertelen frissítéskor a felhasználónak újra be kell jelentkeznie. A hibás felhasználónév és jelszó azonos 401-es hibaüzenetet ad, így a bejelentkezési válasz nem árulja el, hogy melyik adat volt hibás.

Kijelentkezéskor a platform-service visszavonja a refresh tokenhez tartozó teljes munkamenetet, a válasz pedig mindkét cookie-t törli; a frontend az élő WebSocket-kapcsolatot is bezárja. A már kiadott access token nem vonható vissza azonnal: a gateway a lejáratáig, legfeljebb 15 percig elfogadhatja. A rövid élettartam korlátozza ezt az időablakot.

#### 2.5.2 Jelszavak, jogosultságok és bemenetek

A fiókokat az ASP.NET Core Identity kezeli. A jelszót a beépített PasswordHasher V3 formátumban tárolja: PBKDF2, HMAC-SHA512, 128 bites véletlen só és 100 000 iteráció. A jelszó soha nem kerül adatbázisba olvasható formában. A felhasználónév 3–20 angol betűből, számból, `_` vagy `-` karakterből állhat; az e-mail-cím kötelező és legfeljebb 254 karakteres. Mindkettő egyedisége kis- és nagybetűtől független. A jelszó 8–128 Unicode kódpont lehet, összetételi szabályok nélkül. Az e-mail-címet a rendszer nem ellenőrzi, mert nem küld e-mailt.

A frontend az űrlapokban előzetesen ellenőrzi a regisztráció és a bejelentkezés adatait, de ez csak felhasználói segítség: a platform-service minden bemenetet a FluentValidation segítségével ismét ellenőriz. Hibás bemenetnél mezőszintű, egységes ProblemDetails-válasz érkezik. A backend nem bízik a kliens által megadott felhasználói azonosítóban: azt az Envoy által ellenőrzött JWT-ből veszi, amelyből a gateway az identitásfejléceket állítja be. A felhasználóhoz kötött jogosultságokat – például, hogy egy játszma szereplője-e, illetve mely előzményeket kérdezheti le – az adott szolgáltatás ellenőrzi.

Az ASP.NET Core Identity és az EF Core paraméterezett SQL-lekérdezésekkel éri el az adatbázist, ezért a felhasználói bemenet nem SQL-kódként kerül végrehajtásra. A felhasználónév és az e-mail egyediségét adatbázis-egyedi indexek is védik, párhuzamos regisztráció esetén is. A szolgáltatások szerződései és a szerveroldali validátorok határozzák meg az elfogadott bemeneti formátumot; a frontend validációja nem helyettesíti ezeket.

#### 2.5.3 Hálózati és kérésbiztonság

A böngésző és a rendszer között TLS védi a HTTPS- és WSS-kapcsolatot. Az Envoy zárja le a TLS-t, ellenőrzi az access tokent és a kérések originjét, és korlátozza a bejelentkezési kísérleteket. Az origin-ellenőrzés a `SameSite=Strict` cookie-beállítással együtt csökkenti a CSRF-kockázatot.

### 2.6 Fő folyamatok

Ez a fejezet a rendszer öt fő folyamatát mutatja be szekvenciadiagramokon. Az ábrák csak a komponensek közötti üzeneteket mutatják.

#### 2.6.1 Bejelentkezés és hitelesített kérés

```mermaid
sequenceDiagram
    participant B as Böngésző
    participant E as Envoy
    participant P as platform-service
    participant DB as PostgreSQL

    B->>E: POST /api/auth/login
    E->>E: origin ellenőrzése, rate limit
    E->>P: továbbítás
    P->>DB: jelszó ellenőrzése, munkamenet mentése
    P-->>B: 200, access és refresh token cookie-ban

    B->>E: GET /api/games, access token cookie-ban
    E->>E: a token ellenőrzése
    E->>P: kérés x-user-id és x-user-name fejléccel
    P-->>B: 200

    Note over B,E: Az access token lejárt.
    B->>E: GET /api/games
    E-->>B: 401
    B->>E: POST /api/auth/refresh, refresh token cookie-ban
    E->>P: továbbítás
    P->>DB: refresh token cseréje
    P-->>B: 204, új tokenek cookie-ban
    B->>E: a kérés megismétlése
```

*Bejelentkezés, hitelesített kérés és a tokenek frissítése*

A regisztráció ugyanígy zajlik, csak előtte létrejön a fiók. A tokeneket a gateway ellenőrzi, a platform-service csak az identitásfejlécekből ismeri meg a felhasználót. Ha a frissítés is 401-et ad, a felhasználónak újra be kell jelentkeznie.

#### 2.6.2 Párosítás és élő játszma két játékos között

```mermaid
sequenceDiagram
    participant A as Böngésző, 1. játékos
    participant C as Böngésző, 2. játékos
    participant G as game-service
    participant R as Redis

    Note over A,G: A Socket.IO-kapcsolatok a gatewayen keresztül épülnek fel.
    A->>G: joinQueue
    G->>R: beállás a sorba
    G-->>A: nyugta
    C->>G: joinQueue
    G->>R: párosítás és a játszma létrehozása
    G-->>C: nyugta
    G-)A: gameStarted
    G-)C: gameStarted

    loop amíg a játszma tart
        A->>G: makeMove
        G->>G: a lépés és az óra ellenőrzése
        G->>R: a lépés mentése
        G-->>A: nyugta
        G-)A: moveMade
        G-)C: moveMade
    end

    G->>R: a játszma lezárása és az esemény az outboxba
    G-)A: gameEnded
    G-)C: gameEnded
```

*Párosítás és élő játszma*

A game-service a sorban legrégebben váró felhasználót párosítja az új jelentkezővel, és véletlenszerűen sorsolja a színeket. A Redis-műveletek atomiak, így két egyszerre érkező esemény sem hoz létre két játszmát, és egy elavult lépést sem fogad el. A lépés szabályosságáról mindig a game-service dönt.

#### 2.6.3 Játszma a gépi ellenfél ellen

```mermaid
sequenceDiagram
    participant U as Böngésző
    participant G as game-service
    participant R as Redis
    participant EN as engine-service

    U->>G: startBotGame
    G->>R: a játszma létrehozása
    G-->>U: nyugta
    G-)U: gameStarted

    U->>G: makeMove
    G->>R: a lépés mentése
    G-->>U: nyugta
    G-)U: moveMade
    G->>EN: POST /moves az új állással
    EN-->>G: a gépi lépés
    G->>R: a gépi lépés mentése
    G-)U: moveMade

    alt az ismételt kérés is sikertelen
        G->>R: a játszma lezárása megszakadtként
        G-)U: gameEnded
    end
```

*Játszma a gépi ellenfél ellen*

A gépi lépést a game-service a felhasználó lépésének nyugtázása után, attól függetlenül kéri el, így a nyugta nem vár a motorra. Ha a gép világossal játszik, az első lépését rögtön a játszma kezdete után kéri. Ha a játszma közben véget ért, például feladással, a későn érkező gépi lépést eldobja.

#### 2.6.4 A befejezett játszma átadása és mentése

```mermaid
sequenceDiagram
    participant G as game-service
    participant R as Redis
    participant MQ as RabbitMQ
    participant P as platform-service
    participant DB as PostgreSQL

    G->>R: a játszma lezárása és az esemény az outboxba, egy tranzakcióban
    G->>MQ: game.finished.v1, mandatory jelzővel
    MQ-->>G: publisher confirm
    G->>R: az esemény törlése az outboxból

    MQ->>P: kézbesítés a platform.game-finished sorból
    P->>DB: a játszma mentése, ha még nincs feldolgozva
    P->>MQ: nyugtázás a tranzakció után

    alt a broker nem érhető el, vagy nincs kötött sor
        Note over G,R: Az esemény az outboxban marad, és a game-service később újraküldi.
    else az esemény már fel van dolgozva
        P->>MQ: nyugtázás változtatás nélkül
    else az üzenet érvénytelen
        MQ->>MQ: a platform.game-finished.dlq sorba kerül
    end
```

*A befejezett játszma útja a game-service-től az adatbázisig*

A játszma lezárása és az esemény outboxba írása egy tranzakcióban történik, ez a transactional outbox minta [34], ezért egy lezárt játszma eseménye nem veszhet el. Az esemény csak a broker megerősítése után kerül ki az outboxból, a platform-service pedig csak a mentés után nyugtáz. Így a kézbesítés legalább egyszeri, és az ismételt kézbesítést a platform-service az esemény azonosítója alapján szűri ki.

#### 2.6.5 Játszmaelőzmények és visszajátszás

```mermaid
sequenceDiagram
    participant B as Böngésző
    participant E as Envoy
    participant P as platform-service
    participant DB as PostgreSQL

    B->>E: GET /api/games?page=1
    E->>P: kérés identitásfejlécekkel
    P->>DB: a felhasználó játszmái, a legújabbal kezdve
    P-->>B: egy oldal a játszmákból

    B->>E: GET /api/games/{gameId}
    E->>P: kérés identitásfejlécekkel
    P->>DB: a játszma a lépéseivel
    P-->>B: a játszma vagy 404
    B->>B: a lépések visszajátszása chess.js-sel
```

*Játszmaelőzmények lekérdezése és visszajátszás*

A platform-service csak a bejelentkezett felhasználó játszmáit adja vissza, egy másik felhasználó játszmájára 404-et válaszol. A lépések UCI-jelöléssel érkeznek. A frontend a chess.js-sel visszajátssza őket, így lépésenként mutatja az állást a táblán, a lépéslistát pedig algebrai jelöléssel.

### 2.7 A játszma állapotai

A game-service kezeli a felhasználók várakozási és aktív játszmaállapotát, valamint a játszmák teljes életciklusát. Egy felhasználó egyszerre vagy szabad, vagy a párosításra vár, vagy egy játszmában vesz részt. A várósorba lépéskor, illetve AI-ellenfél indításakor a szolgáltatás ellenőrzi ezt az állapotot; a már várakozó vagy játszó felhasználó újabb ilyen kérést nem indíthat. Ha van várakozó ellenfél, a párosítás azonnal megtörténik, és mindkét játékos `gameStarted` eseményt kap. AI elleni játék is azonnal létrejön. A játékosok színe véletlenszerű.

```mermaid
stateDiagram-v2
    [*] --> Szabad
    state "Várósorban" as Varosorban
    state "Aktív játszma" as Jatszmaban
    state "Befejezett" as Befejezett
    Szabad --> Varosorban: joinQueue
    Varosorban --> Szabad: leaveQueue vagy az utolsó kapcsolat bontása
    Varosorban --> Jatszmaban: párosítás, gameStarted
    Szabad --> Jatszmaban: startBotGame, gameStarted
    Jatszmaban --> Jatszmaban: szabályos lépés, moveMade
    Jatszmaban --> Befejezett: matt, patt, döntetlen, feladás, időtúllépés vagy motorhiba
    Befejezett --> Szabad: gameEnded, aktív állapot törlése
    note right of Befejezett: A game.finished.v1 esemény a lezárással együtt az outboxba kerül, a továbbítása aszinkron.
```

*Egy felhasználó állapotai a párosítástól a játszma végéig*

Az aktív játszmában a game-service ellenőrzi a lépések szabályosságát és a soron következő játékost. Érvényes lépés után frissíti a pozíciót és az órát, majd `moveMade` eseményt küld a játékosok minden aktív kapcsolatának. AI ellen a game-service kéri a motor lépését; a motor válasza ugyanúgy a játszma állapotát módosító lépés. Újracsatlakozáskor a kliens a `getState` eseménnyel kérheti le, hogy várósorban van-e, illetve a folyamatban lévő játszma állapotát. A kapcsolat megszakadása önmagában nem fejezi be az aktív játszmát: a játékos visszacsatlakozhat, az órája pedig tovább fut. Ha a várakozó felhasználó utolsó kapcsolata is megszűnik, kikerül a sorból. Az aktív játszmából feladással lehet kilépni.

A játszma mattal, pattal, háromszori ismétlés, az 50 lépéses szabály vagy elégtelen anyag miatt döntetlennel, feladással vagy időtúllépéssel érhet véget. Ha a sakkmotor ismételt kérése is sikertelen, a játszma `aborted` eredménnyel, `engineFailure` okkal zárul. Időtúllépéskor a soron lévő játékos veszít; kivétel, ha az ellenfélnek csak királya, vagy királya és egy futója vagy huszárja maradt, mert ekkor döntetlen az eredmény. A platform automatikusan alkalmazza a háromszori ismétlés és az 50 lépés szabályát, külön játékosi igénylés nélkül. A lezárás oka a `gameEnded` eseményben jelenik meg: `checkmate`, `stalemate`, `threefoldRepetition`, `fiftyMoveRule`, `insufficientMaterial`, `resignation`, `timeout` vagy `engineFailure`.

A játszma szerveroldali sakkórája játékosonként 10 perc, lépésenkénti többletidő nélkül. A fehér órája indul el a kezdéskor, kivéve, ha a fehér a motor: ilyenkor az első motorlépés után indul a felhasználó órája. Két emberi játékos esetén minden lépés után a másik játékos órája fut. AI ellen a motor gondolkodási ideje alatt a felhasználó órája megáll, majd a motor lépésének rögzítésekor újraindul. A game-service számolja az eltelt időt, Redisben tárolja az óra állapotát és határidejét, és lejáratkor akkor is lezárja a játszmát, ha nem érkezik új kliensesemény. A lezáráskor a szolgáltatás értesíti a játékosokat `gameEnded` eseménnyel, és a `game.finished.v1` eseményt a játszma lezárásával együtt az outboxba írja; az outbox RabbitMQ-n keresztül továbbítja az eredményt a platform-service-nek, amely elmenti a játszmaelőzménybe.

### 2.8 Adat- és adatbázisterv

Ebben a fejezetben a rendszer által tárolt adatokat és azok adatbázisra történő leképzését ismertetjük. A hosszú távon megőrzendő adatok, vagyis a felhasználói fiókok, a munkamenetek és a befejezett játszmák a platform-service PostgreSQL-adatbázisában vannak. A folyamatban lévő játszmák állapota a game-service Redis-tárolójában van. A két tároló között nincs közvetlen kapcsolat, egy játszma a befejezésekor egy üzenettel kerül át a PostgreSQL-be.

#### 2.8.1 Az adatbázis entitás-relációs diagramja

A platform-service az adatbázist az Entity Framework Core 10 objektum-relációs leképezőn és az Npgsql szolgáltatón keresztül éri el. A sémát a C#-osztályokból és az entitáskonfigurációkból az EF Core migrációi hozzák létre. A konténerképben a migrációk egy önállóan futtatható migrációs csomagban vannak, amelyet egy külön konténer futtat le a szolgáltatás indulása előtt.

Az entitások leírása előtt érdemes áttekinteni, milyen leképzéseket használunk.

- Egy **entitástípus** egy táblának felel meg, és minden példánya egy sor. Az elsődleges kulcs mindenhol UUID, amelyet nem az adatbázis, hanem az alkalmazás állít elő 7-es verziójú UUID-ként [35]. Ez egy időbélyeggel kezdődik, így időrendben növekszik, az indexben jobb a lokalitása, mint egy véletlen UUID-nak, és már a beszúrás előtt ismert. A játszmák azonosítóját a game-service állítja elő a játszma kezdetekor.
- Egy **egy-több kapcsolat** az N oldalon lévő idegen kulccsal valósul meg. A munkamenet és a refresh tokenjei között a munkamenet oldalán egy gyűjtemény is van. A felhasználó és a munkamenetei között viszont csak az azonosító, mert a Domain nem ismeri az Identity felhasználótípusát. Mindkét kapcsolat kaszkádoltan töröl.
- Egy **árnyéktulajdonság** szerepel az EF Core modelljében és az adatbázisban, de a C#-osztályban nem. Ilyen a refresh token `session_id` idegen kulcsa és a játszmát jelentő esemény `event_id` azonosítója, így ezek nem terhelik a Domain osztályait.
- Egy **komplex típus** [36] kulcs és identitás nélküli értékobjektum, amelyet az EF Core a tulajdonos táblájának oszlopaiba képez le. Ilyen a játszma két játékosa és az időkontrollja, így egy játszma egyetlen sor marad.
- Egy **primitív gyűjtemény** szövegek listáját egyetlen PostgreSQL-tömboszlopba képezi le. Így tárolódnak egy játszma lépései egy `text[]` oszlopban, a lépések sorrendjében.
- Egy **konkurenciatoken** olyan oszlop, amelynek a betöltött értékét az EF Core a módosítás feltételébe is beleírja. A refresh token `replaced_at` oszlopa ilyen, így két egyidejű frissítés közül csak az egyik tudja lecserélni ugyanazt a tokent.
- Az **elnevezési konvenció** minden táblát és oszlopot snake_case formában nevez el, például a `StartedAt` tulajdonságból `started_at` oszlop lesz.
- Az **időpontok** `timestamptz`, vagyis `timestamp with time zone` oszlopokba kerülnek, mindig UTC szerint.

Minden use case a végén egyetlen mentéssel véglegesíti a módosításait, így azok egy tranzakcióban kerülnek az adatbázisba, vagy egyáltalán nem. Egy regisztráció például a felhasználót, az első munkamenetét és annak refresh tokenjét egyszerre menti.

A teljes sémát az alábbi ábra mutatja. A PK az elsődleges kulcsot, az FK az idegen kulcsot, az UK az egyedi indexet jelöli.

```mermaid
erDiagram
    users ||--o{ sessions : "user_id"
    sessions ||--o{ refresh_tokens : "session_id"
    users ||--o{ user_claims : "user_id"
    users ||--o{ user_logins : "user_id"
    users ||--o{ user_tokens : "user_id"

    users {
        uuid id PK
        varchar(256) user_name
        varchar(256) normalized_user_name UK
        varchar(256) email
        varchar(256) normalized_email UK
        boolean email_confirmed
        text password_hash
        text security_stamp
        text concurrency_stamp
        text phone_number
        boolean phone_number_confirmed
        boolean two_factor_enabled
        timestamptz lockout_end
        boolean lockout_enabled
        integer access_failed_count
    }

    sessions {
        uuid id PK
        uuid user_id FK
        timestamptz started_at
        timestamptz revoked_at
    }

    refresh_tokens {
        uuid id PK
        uuid session_id FK
        bytea token_hash UK
        timestamptz issued_at
        timestamptz expires_at
        timestamptz replaced_at
    }

    games {
        uuid id PK
        uuid event_id UK
        text variant
        text white_kind
        uuid white_user_id
        text white_name
        text black_kind
        uuid black_user_id
        text black_name
        text result
        text reason
        text[] moves
        bigint time_control_initial_ms
        timestamptz started_at
        timestamptz ended_at
    }

    user_claims {
        integer id PK
        uuid user_id FK
        text claim_type
        text claim_value
    }

    user_logins {
        text login_provider PK
        text provider_key PK
        text provider_display_name
        uuid user_id FK
    }

    user_tokens {
        uuid user_id PK, FK
        text login_provider PK
        text name PK
        text value
    }
```

*Az adatbázis sémája*

A `games` táblának nincs idegen kulcsa a `users` táblára, pedig a `white_user_id` és a `black_user_id` egy felhasználóra mutat. Ez szándékos, mert egy idegen kulcs egy ismeretlen felhasználói azonosítóval érkező játszmát egészében elutasítana, így az a másik játékos előzményeiből is hiányozna.

Az indexek és a céljuk a következők. Ezeken kívül az Identity technikai tábláinak `user_id` oszlopán is van egy-egy index.

| Index | Oszlop | Egyedi | Célja |
|---|---|---|---|
| `ix_users_normalized_user_name` | `users.normalized_user_name` | igen | a felhasználónév egyedisége és a bejelentkezés keresése |
| `ix_users_normalized_email` | `users.normalized_email` | igen | az e-mail-cím egyedisége |
| `ix_sessions_user_id` | `sessions.user_id` | nem | egy felhasználó munkamenetei |
| `ix_refresh_tokens_token_hash` | `refresh_tokens.token_hash` | igen | a token megkeresése frissítéskor |
| `ix_refresh_tokens_session_id` | `refresh_tokens.session_id` | nem | egy munkamenet tokenjei |
| `ix_refresh_tokens_expires_at` | `refresh_tokens.expires_at` | nem | a lejárt tokenek törlése |
| `ix_games_event_id` | `games.event_id` | igen | az ismételten kézbesített esemény felismerése |
| `ix_games_white_user_id` | `games.white_user_id` | nem | a felhasználó világossal játszott játszmái |
| `ix_games_black_user_id` | `games.black_user_id` | nem | a felhasználó sötéttel játszott játszmái |

A két utolsó indexet egy migráció SQL-paranccsal hozza létre, mert az EF Core 10 egy komplex típus tulajdonságára nem tud indexet tenni. A játszmalista a `white_user_id = @user OR black_user_id = @user` feltétellel kérdez, amelyet a PostgreSQL a két index bitmapjének egyesítésével válaszol meg [37]. Egy felhasználónak kevés játszmája van ahhoz, hogy az `ended_at` szerinti rendezés a memóriában is gyors legyen.

#### 2.8.2 Entitások

A következő alfejezetek az egyes entitásokat írják le. Az adatmodell osztálydiagramját az alábbi ábra mutatja. A `PlatformUser` osztály az Infrastructure rétegben van, a többi a Domainben. A felhasználóra a munkamenet és a játékos is csak az azonosítójával hivatkozik.

```mermaid
classDiagram
    direction LR

    class PlatformUser {
        +Guid Id
        +string UserName
        +string Email
        +string PasswordHash
    }

    class Session {
        +Guid Id
        +Guid UserId
        +DateTimeOffset StartedAt
        +DateTimeOffset RevokedAt
        +IReadOnlyCollection~RefreshToken~ RefreshTokens
        +Start(userId, refreshTokenHash, now)$ Session
        +Refresh(presentedTokenHash, newTokenHash, now) RefreshOutcome
        +Revoke(now)
    }

    class RefreshToken {
        +Guid Id
        +byte[] TokenHash
        +DateTimeOffset IssuedAt
        +DateTimeOffset ExpiresAt
        +DateTimeOffset ReplacedAt
    }

    class Game {
        +Guid Id
        +string Variant
        +Player White
        +Player Black
        +string Result
        +string Reason
        +IReadOnlyList~string~ Moves
        +TimeControl TimeControl
        +DateTimeOffset StartedAt
        +DateTimeOffset EndedAt
        +Record(id, variant, white, black, result, reason, moves, timeControl, startedAt, endedAt)$ Game
        +IsPlayedBy(userId) bool
    }

    class Player {
        <<értékobjektum>>
        +string Kind
        +Guid UserId
        +string Name
        +Create(kind, userId, name)$ Player
    }

    class TimeControl {
        <<értékobjektum>>
        +long InitialMs
    }

    Session "1" *-- "*" RefreshToken
    Session ..> PlatformUser : UserId
    Game "1" *-- "2" Player : White, Black
    Game "1" *-- "1" TimeControl
    Player ..> PlatformUser : UserId
```

*Az adatmodell osztálydiagramja. Az aláhúzott metódusok statikusak.*

##### Felhasználó entitás

Célja egy felhasználói fiók adatainak tárolása, vagyis a felhasználónévé, az e-mail-címé és a jelszó hashéé.

**Leképzése a kódban** a `PlatformUser` osztály az Infrastructure rétegben. Az ASP.NET Core Identity `IdentityUser<Guid>` osztályából származik, és saját mezője nincs. A Domainben nincs felhasználó entitás, mert a felhasználóknak nincs a fiókjukon túli üzleti adata.

**Leképzése az adatbázisban** a `users` tábla egy-egy sora.

A **tulajdonságait** az alábbi táblázat sorolja fel.

| C# mezőnév | C# típus | PostgreSQL típus |
|---|---|---|
| `Id` | `Guid` | `uuid`, elsődleges kulcs |
| `UserName` | `string?` | `varchar(256)` |
| `NormalizedUserName` | `string?` | `varchar(256)`, egyedi index |
| `Email` | `string?` | `varchar(256)` |
| `NormalizedEmail` | `string?` | `varchar(256)`, egyedi index |
| `PasswordHash` | `string?` | `text` |
| `SecurityStamp` | `string?` | `text` |
| `ConcurrencyStamp` | `string?` | `text`, konkurenciatoken |
| `EmailConfirmed` | `bool` | `boolean` |
| `PhoneNumber` | `string?` | `text` |
| `PhoneNumberConfirmed` | `bool` | `boolean` |
| `TwoFactorEnabled` | `bool` | `boolean` |
| `LockoutEnd` | `DateTimeOffset?` | `timestamptz` |
| `LockoutEnabled` | `bool` | `boolean` |
| `AccessFailedCount` | `int` | `integer` |

- Az `Id` mező a felhasználó egyedi azonosítója, egy 7-es verziójú UUID, amelyet a platform-service a regisztrációkor oszt ki. Minden szolgáltatás ezzel hivatkozik a felhasználóra, ez kerül az access token `sub` claimjébe és a játszmák játékosaihoz is.
- A `UserName` mező a felhasználónév, amellyel a felhasználó bejelentkezik, és amely a játszmákban megjelenik. Az oszlop hossza az Identity alapértelmezése, a szűkebb szabályt a validátor ellenőrzi.
- A `NormalizedUserName` mező a felhasználónév nagybetűs alakja, amelyet az Identity állít elő. Az egyedi indexe miatt két felhasználónév a kis- és nagybetűktől függetlenül sem egyezhet, és a bejelentkezés is ezen keres.
- Az `Email` mező az e-mail-cím, amely regisztrációkor kötelező. A rendszer nem ellenőrzi, mert nem küld e-mailt.
- A `NormalizedEmail` mező az e-mail-cím nagybetűs alakja. Az Identity alapértelmezés szerint nem egyedi indexet tesz rá, ezt az entitáskonfiguráció teszi egyedivé, így két egyidejű regisztráció sem kaphatja meg ugyanazt a címet.
- A `PasswordHash` mező a jelszó sózott PBKDF2-hashe az Identity formátumában. A hash a saját paramétereit is tárolja, így a paraméterek későbbi szigorítása után a régi hashek is ellenőrizhetők maradnak.
- A `SecurityStamp` és a `ConcurrencyStamp` mezőt az Identity kezeli. Az utóbbi az EF Core konkurenciatokenje a felhasználó módosításaihoz.
- Az `EmailConfirmed`, a `PhoneNumber`, a `PhoneNumberConfirmed`, a `TwoFactorEnabled`, a `LockoutEnd`, a `LockoutEnabled` és az `AccessFailedCount` mező az Identity része, a rendszer nem használja őket. Az e-mail-címet nem ellenőrizzük, telefonszám és kétlépcsős azonosítás nincs, a fiókok zárolása pedig ki van kapcsolva, mert különben bárki kizárhatna egy felhasználót a nevére beírt hibás jelszavakkal.

##### Munkamenet entitás

Célja egy regisztráció vagy bejelentkezés és az abból frissítésekkel származó refresh tokenek összefogása. Egy munkamenet egyetlen sor módosításával visszavonható, és a visszavont munkamenet egyik tokenje sem fogadható el többé.

**Leképzése a kódban** a `Session` osztály a Domain rétegben. Egy új munkamenetet a `Start` metódus hoz létre az első refresh tokenjével. A `Refresh` metódus egy frissítésre ebben a sorrendben alkalmazza a szabályokat. Egy visszavont munkamenet és egy lejárt token nem ad új tokent. Egy még le nem cserélt tokent egy új token vált fel. Egy olyan token mellé, amelyet a rövid türelmi időn belül cseréltek le, szintén új token kerül, így két párhuzamos frissítés, például két böngészőfülről, nem zárja le a munkamenetet. Egy ennél régebben lecserélt token visszatérése lopásra utal, ezért visszavonja a munkamenetet. A `Revoke` metódust a kijelentkezés hívja.

**Leképzése az adatbázisban** a `sessions` tábla egy-egy sora.

A **tulajdonságait** az alábbi táblázat sorolja fel.

| C# mezőnév | C# típus | PostgreSQL típus |
|---|---|---|
| `Id` | `Guid` | `uuid`, elsődleges kulcs |
| `UserId` | `Guid` | `uuid`, idegen kulcs a `users` táblára |
| `StartedAt` | `DateTimeOffset` | `timestamptz` |
| `RevokedAt` | `DateTimeOffset?` | `timestamptz` |
| `RefreshTokens` | `RefreshToken` gyűjtemény | nincs oszlopa |

- Az `Id` mező a munkamenet egyedi azonosítója, egy 7-es verziójú UUID, amelyet a Domain állít elő.
- A `UserId` mező tárolja, hogy melyik felhasználóhoz tartozik a munkamenet. A felhasználó törlése a munkameneteit is törli.
- A `StartedAt` mező a regisztráció vagy a bejelentkezés időpontja.
- A `RevokedAt` mező a visszavonás időpontja, amelyet a kijelentkezés vagy egy észlelt újrafelhasználás állít be. Amíg üres, a munkamenet érvényes.
- A `RefreshTokens` mező a munkamenet refresh tokenjeinek gyűjteménye. Frissítéskor a szolgáltatás csak a bemutatott tokent tölti be a munkamenettel, mert egy aktív munkamenet sok tokent gyűjt össze.

##### Refresh token entitás

Célja egy munkamenet egy refresh tokenjének tárolása a token hashével.

**Leképzése a kódban** a `RefreshToken` osztály a Domain rétegben, amelyet csak a `Session` osztály hoz létre és cserél le.

**Leképzése az adatbázisban** a `refresh_tokens` tábla egy-egy sora.

A **tulajdonságait** az alábbi táblázat sorolja fel.

| C# mezőnév | C# típus | PostgreSQL típus |
|---|---|---|
| `Id` | `Guid` | `uuid`, elsődleges kulcs |
| `SessionId` | nincs a C#-osztályban | `uuid`, idegen kulcs a `sessions` táblára |
| `TokenHash` | `byte[]` | `bytea`, egyedi index |
| `IssuedAt` | `DateTimeOffset` | `timestamptz` |
| `ExpiresAt` | `DateTimeOffset` | `timestamptz`, index |
| `ReplacedAt` | `DateTimeOffset?` | `timestamptz`, konkurenciatoken |

- Az `Id` mező a token sorának egyedi azonosítója, egy 7-es verziójú UUID.
- A `SessionId` árnyéktulajdonság tárolja, hogy melyik munkamenethez tartozik a token. A munkamenet törlése a tokenjeit is törli.
- A `TokenHash` mező a token SHA-256 hashe. Maga a token egy hosszú véletlen érték, amely a böngésző egy HttpOnly cookie-jába kerül, így az adatbázis egy másolatából sem lehet érvényes tokent szerezni. Egy hosszú véletlen értéket nem lehet kitalálni, ezért elég egy gyors, só nélküli hash, és a szolgáltatás a tokent az egyedi index alapján találja meg.
- Az `IssuedAt` mező a kiadás időpontja.
- Az `ExpiresAt` mező a lejárat időpontja. Az indexét a háttérben rendszeresen futó takarítás használja, amely törli a lejárt tokeneket és azokat a munkameneteket, amelyeknek nem maradt érvényes tokenje.
- A `ReplacedAt` mező azt az időpontot tárolja, amikor egy frissítés új tokenre cserélte a tokent. Amíg üres, ez a munkamenet legújabb tokenje. Konkurenciatoken, ezért a csere `UPDATE` utasítása a `replaced_at IS NULL` feltételt is tartalmazza, és két egyidejű frissítés közül csak az egyik sikerül. A másik egyszer újrapróbálkozik, és ekkor már a türelmi időbe esik.

##### Játszma entitás

Célja egy befejezett játszma tárolása az eredményével és a lépéstörténetével, hogy a játékosai később visszanézhessék.

**Leképzése a kódban** a `Game` osztály a Domain rétegben. Egy játszmát a `Record` metódus hoz létre, amely az időpontokat UTC-re alakítja, az `IsPlayedBy` metódus pedig megmondja, hogy egy felhasználó bármelyik színnel játszott-e benne. A két játékos a `Player`, az időkontroll a `TimeControl` értékobjektum. A változat, az eredmény, az ok és a játékos fajtája szöveg, nem C# enum, így egy szerződés későbbi verziójának új értéke változás nélkül átmegy, és az esemény nem kerül a hibás üzenetek sorába.

**Leképzése az adatbázisban** a `games` tábla egy-egy sora. A játékosoknak és az időkontrollnak nincs saját táblájuk, mert komplex típusok, így a mezőik a `games` tábla `white_`, `black_` és `time_control_` előtagú oszlopaiba kerülnek.

A **tulajdonságait** az alábbi táblázat sorolja fel, a játékos és az időkontroll mezőivel együtt.

| C# mezőnév | C# típus | PostgreSQL típus |
|---|---|---|
| `Id` | `Guid` | `uuid`, elsődleges kulcs |
| `EventId` | nincs a C#-osztályban | `uuid`, egyedi index |
| `Variant` | `string` | `text` |
| `White.Kind`, `Black.Kind` | `string` | `text` |
| `White.UserId`, `Black.UserId` | `Guid?` | `uuid`, index |
| `White.Name`, `Black.Name` | `string` | `text` |
| `Result` | `string` | `text` |
| `Reason` | `string` | `text` |
| `Moves` | `IReadOnlyList<string>` | `text[]` |
| `TimeControl.InitialMs` | `long` | `bigint` |
| `StartedAt` | `DateTimeOffset` | `timestamptz` |
| `EndedAt` | `DateTimeOffset` | `timestamptz` |

- Az `Id` mező a játszma azonosítója, egy 7-es verziójú UUID, amelyet a game-service a játszma kezdetekor állít elő, így a platform-service-nek nem kell sajátot adnia.
- Az `EventId` árnyéktulajdonság annak az eseménynek az azonosítója, amely a játszmát jelentette. Az egyedi indexe és az elsődleges kulcs együtt biztosítja, hogy egy ismételten kézbesített esemény ne hozzon létre második játszmát, így nincs szükség külön táblára a feldolgozott üzeneteknek. A repository állítja be, így a Domain semmit sem tud az üzenetekről.
- A `Variant` mező a játékváltozat, amelynek értéke jelenleg csak `standard` lehet.
- A `Kind` mező a játékos fajtája, amely `user` vagy `bot` lehet. A `Player.Create` metódus csak a `user` fajtájú játékosnál tartja meg a felhasználói azonosítót, így a gépi ellenfél sosem tesz egy játszmát egy felhasználó előzményei közé.
- A `UserId` mező a felhasználó azonosítója, a gépi ellenfélnél üres. Mindkét színnek saját indexe van, ezek adják egy felhasználó játszmalistáját.
- A `Name` mező a felhasználónév, a gépi ellenfélnél pedig `Stockfish bot`.
- A `Result` mező az eredmény, amely `whiteWon`, `blackWon`, `draw` vagy `aborted` lehet. Egy megszakított játszmának nincs győztese.
- A `Reason` mező a befejezés oka, amely `checkmate`, `resignation`, `timeout`, `stalemate`, `threefoldRepetition`, `fiftyMoveRule`, `insufficientMaterial` vagy `engineFailure` lehet.
- A `Moves` mező a lépéstörténet, vagyis a játszma összes lépése UCI-jelöléssel és időrendben, például `e2e4`, gyalogátváltoztatáskor pedig `e7e8q`. Üres, ha a játszma az első lépés előtt ért véget. A lépéseknek nincs külön táblájuk, mert a szolgáltatás egy játszma lépéseit mindig egyben olvassa, és a tömb megtartja a sorrendjüket.
- Az `InitialMs` mező minden felhasználó teljes játékideje ezredmásodpercben.
- A `StartedAt` és az `EndedAt` mező a játszma kezdete és vége. A játszmalista a vég szerint csökkenő sorrendben mutatja a játszmákat, az azonos időben véget ért játszmákat pedig az azonosítójuk szerint rendezi.

A szolgáltatás egyetlen játszmát sem töröl, így a specifikáció által előírt, felhasználónként utolsó 100 játszmánál többet is megőriz. Egy játszma néhány száz bájtos sor, és mindkét játékosé, ezért a régi játszmák törlése a másik játékos előzményeiből is eltüntetné őket.

##### Az Identity technikai entitásai

Az ASP.NET Core Identity tárolói a felhasználókon kívül három további táblát is igényelnek a modellben. A rendszer ezeket nem használja, mert nincs külső szolgáltatón keresztüli bejelentkezés, a felhasználókhoz nem tartoznak további claimek, és az Identity saját tokenjeit sem tároljuk. Mindhárom tábla `user_id` oszlopa idegen kulcs a `users` táblára, kaszkádolt törléssel.

| Tábla | Osztály | Kulcs | További oszlopok |
|---|---|---|---|
| `user_claims` | `IdentityUserClaim<Guid>` | `id` | `user_id`, `claim_type`, `claim_value` |
| `user_logins` | `IdentityUserLogin<Guid>` | `login_provider` és `provider_key` | `provider_display_name`, `user_id` |
| `user_tokens` | `IdentityUserToken<Guid>` | `user_id`, `login_provider` és `name` | `value` |

#### 2.8.3 A futó játszmák adatmodellje (Redis)

A `game-service` a folyamatban lévő játszmák, a játékosok foglaltsági állapotának, a párosítási várósornak és az outbox eseményeknek a tárolására egy dedikált Redis adatbázist használ.

##### A Redis kulcsok szerkezete és típusai

A rendszer a következő kulcsstruktúrát használja a Redisben:

| Kulcs formátum | Típus | Leírás és tartalom |
|---|---|---|
| `user:status:<userId>` | String | A felhasználó aktuális státusza. Értéke `queue`, ha a várósorban áll, vagy `game:<gameId>`, ha aktív játszmában van. Ha a játékos szabad, a kulcs nem létezik. |
| `queue:players` | List | A véletlen ellenfélre váró játékos `UserPlayer` objektuma JSON formátumban: `{ kind: 'user', userId: string, name: string }`. Mivel a párosítás azonnali, a lista hossza legfeljebb 1. |
| `game:<gameId>` | String (JSON) | A futó játszma teljes pillanatnyi állapota JSON-ként szerializálva (játékosok, FEN állás, UCI lépéstörténet, sakkórák, utolsó lépés időbélyege). |
| `game:deadlines` | Sorted Set | A játszmák aktuális lépési határideje. Elem: `<gameId>:<color>` (a soron következő fél), Pontszám (Score): az abszolút lejárati időpont Unix időbélyegként milliszekundumban. |
| `outbox:events` | List | A befejezett partik `game.finished.v1` eseményeit tartalmazó FIFO lista, ahonnan a háttérfolyamat aszinkron publikál a RabbitMQ felé. |

##### A kulcsok belső adatstruktúrája

- **A játszma állapota (`game:<gameId>`):**  
  A kulcs értéke a szerződés szerinti `ExtendedGameState` JSON reprezentációja:
  ```json
  {
    "gameId": "0193c2b4-7d3e-7c2a-9f1e-3b5a6c7d8e9f",
    "variant": "standard",
    "white": { "kind": "user", "userId": "0193c2b4-0001-7000-8000-000000000001", "name": "alice" },
    "black": { "kind": "user", "userId": "0193c2b4-0002-7000-8000-000000000002", "name": "bob" },
    "fen": "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR b KQkq e3 0 1",
    "moves": ["e2e4"],
    "clock": { "whiteMs": 598450, "blackMs": 600000, "running": "black" },
    "timeControl": { "initialMs": 600000 },
    "startedAt": "2026-11-26T16:00:00.000Z",
    "lastMoveTimestamp": 1732636801550
  }
  ```
  *(Megjegyzés: A soron következő játékos színét a rendszer nem redundáns mezőként tárolja, hanem közvetlenül a FEN rekord aktív fél jelöléséből képezi le futásidőben: `fen.split(' ')[1] === 'w' ? 'white' : 'black'`.)*

- **A `game:<gameId>` JSON adatstruktúra tulajdonságai:**

| Mezőnév | TypeScript típus | JSON típus | Leírás |
|---|---|---|---|
| `gameId` | `string` (UUID v7) | `string` | A játszma egyedi azonosítója (RFC 9562). |
| `variant` | `'standard'` | `string` | A játékvariáns (jelenleg standard sakk). |
| `white` | `Player` | `object` | A világos játékos adatai (lehet emberi játékos `UserPlayer` vagy gép `BotPlayer`). |
| `black` | `Player` | `object` | A sötét játékos adatai (lehet emberi játékos `UserPlayer` vagy gép `BotPlayer`). |
| `fen` | `string` (FEN) | `string` | Az aktuális táblaállás FEN (Forsyth–Edwards Notation) formátumban. |
| `moves` | `string[]` (UCI) | `array[string]` | A mérkőzés során eddig megtett lépések UCI formátumban (pl. `["e2e4", "e7e5"]`). |
| `clock` | `Clock` | `object` | Az órák hátralévő ideje (`whiteMs`, `blackMs`) és az épp ketyegő óra színe (`running`). |
| `timeControl` | `TimeControl` | `object` | Időbeállítás: `initialMs` (alapértelmezetten 600 000 ms, azaz 10 perc). |
| `startedAt` | `string` (ISO 8601) | `string` | A játszma kezdetének időbélyege UTC formátumban. |
| `lastMoveTimestamp` | `number` | `number` | Az utolsó szabályos lépés beérkezésének Unix időbélyege (ms). |

- **A határidők kezelése (`game:deadlines`):**  
  A határidőket egy Sorted Set (`ZSET`) tárolja a bizonytalan kulcsonkénti TTL helyett:
  - Humán játékosnál a pontszám a gondolkodási idő abszolút lejárata (`lastMoveTimestamp + clockMs`).
  - Gépi ellenfélnél a bot kérésétől számított 35 másodperces biztonsági korlát (2 × 15s engine timeout + 5s Redis időtúllépés).
  - A háttérfolyamat másodpercenként egyetlen `ZRANGE game:deadlines -inf <most> BYSCORE` lekérdezéssel azonosítja a lejárt partikat, determinisztikusan lezárva azokat.

##### Atomi műveletek Lua szkriptekkel

A több kulcsot érintő konzisztens műveletek atomi Lua szkriptként futnak le, amelyeket a kliens `EVALSHA` paranccsal hív meg:

1. **Párosítás és várósor (`joinQueue`):**  
   Atomi módon ellenőrzi a játékos foglaltságát (`user:status`). Ha szabad és a `queue:players` listában van várakozó, azonnal párosít, generálja a `game:<gameId>` kulcsot véletlen színsorsolással, beállítja mindkét játékos státuszát, és bejegyzi a kezdő határidőt a `game:deadlines` halmazba.
2. **Lépés rögzítése (`makeMove` – Optimista egyidejűségkezelés):**  
   A sakklogikát a Node.js processz futtatja (`chess.js`), a Lua szkript pedig Compare-And-Swap (CAS) ellenőrzést végez: megvizsgálja a tárolt lépésszámot (`#moves == storedMoveCount`). Egyezés esetén atomi módon frissíti a JSON állapotot és a következő játékos határidejét; ütközés esetén a hívó újraolvas, és összesen legfeljebb háromszor próbálkozik.
3. **Játszma lezárása és Transactional Outbox:**  
   Parti végén (matt, feladás, időtúllépés) a szkript egyetlen tranzakcióban törli a játékállapotot, a határidőt, felszabadítja a játékosok `user:status` bejegyzését, és hozzáadja a `game.finished.v1` eseményt az `outbox:events` listához, garantálva az adatvesztésmentes outbox működést.

##### A RedisService által nyújtott interfész a felsőbb rétegek számára

A `game-service`-ben a `RedisService` adathozzáférési rétege a következő kulcsfontosságú műveleteket biztosítja az üzleti réteg (`GameService`) felé:
- `getUserStatus(userId)`: Felhasználó foglaltsági státuszának lekérdezése (`idle`, `queue` vagy `game`).
- `peekQueue()`: A párosítási várósor legrégebben várakozó játékosának lekérdezése a sorból való kivétel nélkül.
- `joinQueue(player, pairing?)`: Játékos sorba állítása, vagy – ha a `peekQueue` talált ellenfelet – az azonnali párosítás és játszmaindítás atomi CAS végrehajtása.
- `leaveQueue(userId)`: Várakozó játékos kiléptetése a párosítási sorból.
- `startGame(userId, game, deadline)`: Új játszma indítása és első határidejének bejegyzése (pl. bot elleni parti esetén).
- `getGame(gameId)`: A játszma aktuális aggregátum állapotának lekérése.
- `saveMove(game, storedMoveCount, deadline)`: Szabályos lépés és új határidő perzisztálása optimista lépésszám-ellenőrzéssel.
- `finishGame(game, storedMoveCount, event)`: Parti lezárása, játékosok foglaltsági státuszának törlése és a `game.finished.v1` esemény atomi outboxba helyezése.
- `getExpiredDeadlines(now)`: Az épp lejárt gondolkodási idők lekérdezése a Sorted Set-ből.
- `claimDeadline(gameId, color, now, until)`: Gépi lépés határidejének atomi átütemezése újrapróbálkozás idejére (másik példány általi átvételhez).
- `peekOutboxEvent()` / `removeOutboxEvent(json)`: Outbox esemény beolvasása, illetve pontos törlése a megerősített RabbitMQ közvetítés után.

### 2.9 GUI-terv

A felület hat oldalból áll, a feliratai angolok.

| Útvonal | Oldal | Ki nyithatja meg |
|---|---|---|
| `/login` | Bejelentkezés | vendég |
| `/register` | Regisztráció | vendég |
| `/` | Lobby | bejelentkezett felhasználó |
| `/game` | Játszma | bejelentkezett felhasználó |
| `/history` | Játszmaelőzmények | bejelentkezett felhasználó |
| `/history/:gameId` | Visszajátszás | bejelentkezett felhasználó |

Minden oldal fejlécében a logó áll, bejelentkezés után pedig a Lobby és a History menüpont, a felhasználó neve és a kijelentkezés gombja is.

#### 2.9.1 Navigáció és átirányítások

- Vendéget a bejelentkezett felhasználóknak szóló oldalak a bejelentkezésre irányítják át, bejelentkezett felhasználót a bejelentkezés és a regisztráció a lobbyba.
- Futó játszma esetén a lobby a játszma oldalára irányít át, futó játszma nélkül a játszma oldala a lobbyba.
- Ismeretlen útvonalon egy „Page not found” oldal jelenik meg.

```mermaid
flowchart LR
    subgraph guest["Vendég"]
        login["/login<br/>Bejelentkezés"]
        register["/register<br/>Regisztráció"]
    end

    subgraph user["Bejelentkezett felhasználó"]
        lobby["/<br/>Lobby"]
        game["/game<br/>Játszma"]
        history["/history<br/>Játszmaelőzmények"]
        replay["/history/:gameId<br/>Visszajátszás"]
    end

    login <-->|"link"| register
    login -->|"sikeres bejelentkezés"| lobby
    register -->|"sikeres regisztráció"| lobby
    lobby -->|"a játszma elindul"| game
    game -->|"Replay the game"| replay
    game -->|"Back to lobby"| lobby
    lobby -->|"All games"| history
    lobby -->|"egy legutóbbi játszma"| replay
    history -->|"egy játszma a listában"| replay
    replay -->|"All games"| history
    replay -->|"Back to lobby"| lobby
    user -->|"Sign out"| login
```

*Navigáció az oldalak között. A fejléc menüpontjai minden bejelentkezett oldalról elérhetők, ezeket az ábra nem mutatja.*

#### 2.9.2 Bejelentkezés és regisztráció

![A regisztráció oldala](images/gui/register.png)

*A regisztráció oldala*

![A bejelentkezés oldala](images/gui/signin.png)

*A bejelentkezés oldala*

A regisztrációs mezők alatt gépelés közben megjelennek a szabályok, és a felület jelzi, melyik teljesül. A felhasználónév 3–20 karakter, csak angol betű, számjegy, aláhúzás és kötőjel, a jelszó 8–128 karakter. A szerver hibái, például egy foglalt felhasználónév, a mező alatt jelennek meg. A sikeres regisztráció be is jelentkeztet. A bal oldali tábla díszítés, egy véletlenszerű ismert megnyitást mutat.

#### 2.9.3 Lobby

![A lobby](images/gui/lobby.png)

*A lobby*

A címkék a játszmák szabályait foglalják össze. A „Find an opponent” gomb a várósorba tesz, ahonnan a „Stop searching” gombbal lehet kilépni, a „Start the game” gomb a gépi ellenfél elleni játszmát indítja. A kártyák alatt a három legutóbbi játszma látható. A bal oldali táblán egy híres megnyitás látható a nevével, amelyet a felület minden látogatáskor véletlenszerűen választ.

#### 2.9.4 Játszma

![Játszma a gépi ellenfél ellen](images/gui/gameai.png)

*Játszma a gépi ellenfél ellen*

![Élő játszma egy másik felhasználó ellen](images/gui/game.png)

*Élő játszma egy másik felhasználó ellen*

A tábla mindig a felhasználó színe felől látszik. Lépni kattintással vagy a bábu áthúzásábal lehet. Gyalogátváltoztatáskor egy felugró ablakban kell kiválasztani a bábut. A jobb oldali kártyák a két játékost mutatják a színükkel és az órájukkal, a gépi ellenfélnél „No clock” felirattal. A „Resign” gombal megerősítés után feladható a játszma. A játszma végén egy eredménykártya jelenik meg, ahonnan a visszajátszásra vagy a lobbyba lehet lépni. Megszakadt kapcsolatnál figyelmeztető sáv jelenik meg.

![A gyalogátváltoztatás ablaka](images/gui/promotion.png)

*A gyalogátváltoztatás ablaka*

#### 2.9.5 Játszmaelőzmények

![A játszmaelőzmények](images/gui/history.png)

*A játszmaelőzmények listája*

A lista oldalanként 20 játszmát mutat időben visszamenőleg. Játszmánként látható az ellnfél, a játszma dátuma, eredménye és a játékos színe. Egy játszmára kattintva a annak visszajátszása nyílik meg.

#### 2.9.6 Visszajátszás

![Egy játszma visszajátszása](images/gui/replay.png)

*Egy befejezett játszma visszajátszása*

A lépéslistában egy lépésre kattintva a tábla az azutáni állást mutatja. A lépések között a gombokkal és a nyíl billentyűkkel is lehet lépkedni.

#### 2.9.7 Témák

![A barna téma](images/gui/theme.png)

*A lobby a barna témával*

A jobb alsó sarokban lévő kapcsolóval a zöld és a barna téma között lehet váltani. A böngésző megjegyzi a választást.

### 2.10 Hibakezelés és hibatűrés

Az elosztott, valós idejű működés során felmerülő hibák kezelésére az alábbi mechanizmusokat valósítottuk meg:

#### 2.10.1 Klienskapcsolat megszakadása és oldal-újratöltés
- **Probléma:** Hálózati ingadozás vagy a böngésző újratöltése (F5) játék közben.
- **Megoldás:** A `game-service` a játszmák állapotát nem a memóriájában, hanem a Redisben tartja; újracsatlakozáskor a kliens egyetlen `getState` kéréssel lekéri a teljes játékállapotot a Redisből (aktuális FEN, lépések és a szerveridő alapján korrigált óraállás). A szerveroldali sakkóra tovább mér, így a 10 perces gondolkodási idő lejártakor a mérkőzés determinisztikusan időtúllépéssel (`timeout`) zárul.

#### 2.10.2 Párhuzamos munkamenetek (több böngészőfül)
- **Probléma:** A felhasználó több lapon vagy eszközön lép be egyidejűleg.
- **Megoldás:** Felhasználói szintű Socket.IO szobák (`user:<userId>`) alkalmazásával minden játék- és óraesemény szinkronban megjelenik valamennyi aktív fülön, és bármelyikről beküldött szabályos lépést elfogadja a rendszer. Kapcsolatbontáskor a játékos csak akkor kerül ki a várósorból, ha az utolsó aktív kapcsolata is megszűnt.

#### 2.10.3 Sakkmotor lassulása vagy hibája (AI játszma)
- **Probléma:** A Stockfish motort futtató `engine-service` nem válaszol vagy túlterhelt.
- **Megoldás:** Szigorú, 15 másodperces időkorlát (`REQUEST_TIMEOUT_MS = 15000`) és pontosan egy automatikus újrapróbálkozás. Második hiba esetén a parti nem ragad be: a rendszer `aborted` eredménnyel és `engineFailure` indoklással lezárja a mérkőzést, és elmenti az előzményekbe. A bot válaszideje alatt a játékos órája áll.

#### 2.10.4 RabbitMQ vagy platform-service elérhetetlensége parti végén
- **Probléma:** Befejezéskor az üzenetbróker vagy a háttéradatbázis nem elérhető.
- **Megoldás (Transactional Outbox):** A parti lezárása és a `game.finished.v1` esemény Redisbe írása egyetlen atomi Lua szkriptben fut le, így a játékosok számára a parti azonnal lezárul. Amíg a RabbitMQ nem érhető el, az esemény az outboxban marad, és az `OutboxPublisher` a kapcsolat helyreállása után elküldi. Amíg a `platform-service` nem fut, az esemény a tartós `platform.game-finished` sorban várakozik.

#### 2.10.5 game-service vagy Redis újraindulása
- **Probléma:** Konténer-összeomlás vagy virtuális gép újraindulása.
- **Megoldás:** A `game-service` a memóriájában nem tárol játszmaállapotot, ezért újraindulás után azonnal folytatni tudja a játszmákat. A Redis az AOF (`appendonly yes`) perzisztencia révén a dedikált kötetről (`redis-data`) helyreállítja az összes futó játszmát, határidőt és outbox eseményt.

#### 2.10.6 Lejárt access token kezelése mérkőzés alatt
- **Probléma:** A 15 perces JWT access token lejár egy elhúzódó játszma során.
- **Megoldás:** A WebSocket kapcsolat hitelesítése a handshake fázisban történik az Envoy szintjén; a már felépült TCP kapcsolatot a token lejárata nem bontja fel. A REST kérésekhez a frontend a háttérben, a HTTP-only cookie-ban lévő refresh token segítségével észrevétlenül új tokent kér a `/api/auth/refresh` végponton.

#### 2.10.7 Egységes hibakezelési formátum
- **Probléma:** Különböző protokollok eltérő hibaválasz-struktúrái.
- **Megoldás:** REST API hívásoknál az IETF RFC 9457 szabvány szerinti `application/problem+json` (`ProblemDetails`) formátumot használjuk. WebSocketen az esemény nyugtája a szerződésben rögzített hibakódot hoz, például `alreadyInGame`, `gameNotFound`, `notYourTurn`, `illegalMove`, `invalidPayload` vagy `internalError`. Ha a kód elavult nézetet jelez, a frontend újra lekéri a játszma állapotát, egyébként hibaüzenetet jelenít meg.

---

### 2.11 Skálázhatóság

A mikroszolgáltatás-architektúra tervezésekor a horizontális bővíthetőség kulcsfontosságú szempont volt:

#### 2.11.1 Szolgáltatások horizontális skálázhatósága
- **`engine-service` (Python / Stockfish):** Teljesen állapotmentes, CPU-intenzív szolgáltatás. Tetszőleges számú párhuzamos példányban futtatható egy belső terheléselosztó mögött.
- **`platform-service` (ASP.NET Core):** Teljesen állapotmentes REST API. Az Envoy aszimmetrikus kulcspárral érvényesíti a tokeneket, a kérések bármelyik példányra eloszthatók, az adatbázis-kapcsolatokat beépített pool kezeli.
- **`game-service` (NestJS):** Mivel a játszmaállapot a központi Redisben található, bármelyik példány kiszolgálhat bármelyik játszmát, a határidők ellenőrzését és az outbox továbbítását pedig bármelyik példány ütközésmentesen elvégezheti. Egy példány az eseményeit csak a hozzá csatlakozott klienseknek tudja elküldeni, ezért több példányhoz a Socket.IO Redis-adapterét is be kellene kötni, amely a példányok között továbbítja az eseményeket. Ez jelenleg nincs megvalósítva, így a game-service egy példányban fut.

#### 2.11.2 Szűk keresztmetszetek és kezelésük
- **Sakkmotor CPU-terhelése:** Egy lépés számítása legfeljebb 8,5 másodpercig tart, és egy példány egyszerre csak egy lépést számol, így egy példány legfeljebb egy processzormagot foglal le.
- **Adattárak terhelése:** A Redis egyszálú memóriamotorja >100 000 op/s áteresztőképességgel bír. A PostgreSQL adatbázist a játékmenet nem terheli: partinként mindössze egyetlen aszinkron mentés történik a legvégén.

#### 2.11.3 Kapacitástervezés a követelményspecifikációhoz
A követelményspecifikáció **legalább 1 000 regisztrált felhasználó és 100 egyidejűleg futó aktív játszma** kiszolgálását írja elő. Becslésünk szerint ehhez a következő erőforrások kellenek.
- **Memóriaigény:** 100 aktív játszma adatai a Redisben összesen kevesebb mint **1 MB** memóriát igényelnek (2–3 KB/parti).
- **Hálózati átvitel:** 100 párhuzamos meccs átlagosan másodpercenként 30–50 lépést és kb. **100–150 kisméretű WebSocket keretet/mp** forgalmat generál, ami elhanyagolható sávszélességet igényel.
- **Erőforrás-kihasználtság:** Ember-ember mérkőzések esetén a 2 vCPU-s, 4 GB RAM-os `Standard_B2als_v2` virtuális gép bőven elegendő ehhez. Terheléses mérést nem végeztünk, ezért ez is becslés.

#### 2.11.4 Skálázás az éles felhőkörnyezetben

Ha a terhelés kinőné az egyetlen virtuális gépet, a következő lépések jöhetnek szóba.

- **Automatikus skálázás:** Egy Kubernetes-klaszteren, például az AKS-en az `engine-service` példányai processzorterhelés alapján, például 70% felett, automatikusan skálázhatók (HPA).
- **Menedzselt szolgáltatások:** Az adattárolók menedzselt Azure-szolgáltatásokra cserélhetők, például az Azure Database for PostgreSQL-re és az Azure Managed Redisre, így a skálázásuk és a mentésük az Azure feladata lenne.

### 2.12 A nem funkcionális követelmények teljesítése

A követelményspecifikációban meghatározott nem funkcionális követelmények szervesen formálták a rendszer architektúráját és technológiaválasztását. Az alábbi táblázat összefoglalja a követelmények műszaki megvalósítását:

| Kategória | Követelmény | Specifikáció szerinti elvárás | Érintett komponensek | Építészeti megoldás és indoklás |
|---|---|---|---|---|
| **Funkcionalitás** | Biztonság | Jelszavak hashelt tárolása; bemenetek kliens- és szerveroldali validálása; SQL injection védelem; kizárólag titkosított HTTPS és WSS kommunikáció. | `envoy`, `platform-service`, `frontend`, `postgres` | **TLS terminálás:** az Envoy zárja le a TLS-t, a rendszer kívülről csak rajta keresztül érhető el.<br>**Jelszóbiztonság:** ASP.NET Identity PBKDF2 hashelés.<br>**SQL védelem:** EF Core paraméterezett lekérdezések.<br>**Hitelesítés:** ES256 aszimmetrikus JWT tokenek cookie-ban, Same-Origin és CSRF védelemmel. |
| **Használhatóság** | Kezelhetőség | Intuitív és átlátható felület; logikus funkcióelrendezés; lépések egyszerű végrehajthatósága. | `frontend` | **Modern SPA:** React 19 és Chakra UI komponensekkel felépített reszponzív felület.<br>**Interaktív tábla:** A szabályos lépések kiemelése a kliensoldali `chess.js` validáció alapján. |
| **Megbízhatóság** | Adatmentés | Minden befejezett parti eredményének és lépéstörténetének automatikus mentése; felhasználónként az utolsó 100 játszma tárolása. | `game-service`, `redis`, `rabbitmq`, `platform-service`, `postgres` | **Transactional Outbox:** Atomi Redis Lua szkript záráskor.<br>**Megbízható sor:** RabbitMQ Quorum Queue és publisher confirms.<br>**Perzisztens tárolás:** PostgreSQL indexelt séma a teljes UCI lépéslistával. |
| **Teljesítmény** | Válaszidő | Általános kérések (profil, előzmények) kiszolgálása normál terhelés mellett legfeljebb 1,5 másodpercen belül. | `envoy`, `platform-service`, `postgres` | **Aszinkron I/O:** ASP.NET Core aszinkron vezérlők és lapozott EF Core lekérdezések.<br>**Gateway proxy:** Envoy azonnali belső továbbítása minimális overhead mellett. |
| **Teljesítmény** | Valós idejű késleltetés | Élő játszma lépéseinek szinkronizálása WebSocketen keresztül legfeljebb 500 ms alatt. | `frontend`, `envoy`, `game-service`, `redis` | **Kizárólagos WebSocket:** Socket.IO közvetlen duplex csatorna polling nélkül.<br>**In-memory állapot:** Redis ezredmásodperc alatti Lua CAS műveletek; hálózati round-trip tipikusan 20–80 ms. |
| **Teljesítmény** | Skálázhatóság | Legalább 1 000 regisztrált felhasználó és 100 egyidejű aktív játszma párhuzamos kiszolgálása. | Minden komponens | **Állapotmentes backend:** A `game-service` a futó játszmákat Redisben, a `platform-service` az adatait PostgreSQL-ben tartja; a CPU-igényes `engine-service` replikálható.<br>**Alacsony terhelés:** becslésünk szerint 100 futó meccs <1 MB Redis memóriát és csupán 30–50 lépés/mp forgalmat generál. |
| **Támogathatóság** | Platformfüggőség | Teljes funkcionalitás Google Chrome-ban; kielégítő működés Firefox és Edge alatt. | `frontend` | **Szabványos webes technológiák:** Modern ECMAScript/TypeScript, HTML5 és W3C WebSocket API használata böngészőspecifikus függőségek nélkül. |
| **Támogathatóság** | Bővíthetőség | Új játékmódokkal (pl. Chess960) való bővíthetőség minimális kódmódosítással. | `infra/contracts`, `game-service`, `engine-service`, `frontend` | **Szerződésalapú tervezés:** Az OpenAPI és AsyncAPI sémák explicit `variant` mezőt használnak, biztosítva a visszafelé kompatibilis bővíthetőséget. |
| **Támogathatóság** | Hordozhatóság | A kiszolgáló komponensek konténerizált (Docker) környezetben legyenek futtathatók és konfigurálhatók. | Minden komponens, `infra` | **Egységes Docker Compose:** Docker-konténerképek, amelyek módosítás nélkül futtathatók fejlesztői gépen és az éles Azure virtuális gépen is. |

### 2.13 Tesztelés

A projekt automatizált tesztjei a szolgáltatások saját repóiban találhatók. A gyors, külső infrastruktúrát nem igénylő unit- és komponens-tesztek a belső logikát vizsgálják; az integrációs tesztek ott használnak valódi adatbázist, Redis-példányt vagy üzenetközvetítőt, ahol ezek viselkedése a szolgáltatás működésének része. A CI minden szolgáltatásnál futtatja a hozzá tartozó automatizált ellenőrzéseket és buildet. A következő bontás a jelenlegi teszteket, majd külön jelölve a továbbfejlesztési lehetőségeket mutatja be.

#### 2.13.1 Webes kliens (frontend)

- **Unit- és komponens-tesztek:** Vitest, React Testing Library és jsdom segítségével ellenőrzik a kliensoldali logikát és a felületi komponenseket. A lefedett területek közé tartozik többek között a játékszabályok és az óra kezelése, a játékállapot és a kapcsolat állapota, a lobby-műveletek, az űrlapok szabályai, az útvonalvédelem, valamint a játék-, előzmény- és visszajátszásoldal. A böngészőben elérhető, de jsdomból hiányzó funkciókhoz a tesztkörnyezet helyettesítőket használ.
- **API- és fake-tesztek:** a valódi HTTP-kliens, a Socket.IO-kliens és a hibakezelés külön teszteket kap. A fake Auth API, Games API és game socket tesztjei a kliens backend nélküli működését ellenőrzik. A `dev:fake` mód a böngészőben is elindítható, így a felület a szolgáltatások nélkül kipróbálható; a fake implementációk a szerződések példáihoz igazodnak.
- **Jelenlegi korlát és továbbfejlesztés:** ezek a tesztek nem egy telepített teljes rendszert vagy valódi böngészőket automatizálnak. Későbbi lehetőség a Playwright-alapú, több böngésző-kontextust használó, végponttól végpontig tartó tesztelés; a Playwright jelenleg nincs beállítva.
- **Kézi ellenőrzés:** a felhasználói folyamatokat a böngészőben, lehetőség szerint a fake módban és a gateway-en keresztül futó teljes rendszerrel is érdemes kipróbálni.

#### 2.13.2 Platform-service

- **Unit-tesztek:** xUnit v3-mal vizsgálják a domain- és alkalmazási réteg üzleti logikáját, például a regisztrációt, bejelentkezést, munkameneteket, tokeneket, felhasználói szolgáltatásokat, játszmaelőzmény-feldolgozást és validátorokat. Kézzel készített fake repository-k és szolgáltatások, illetve szabályozható tesztóra segítségével a tesztek Docker nélkül futnak.
- **Integrációs tesztek:** a teljes ASP.NET Core alkalmazást memóriában indítják `WebApplicationFactory` segítségével. Ellenőrzik a HTTP-végpontokat, a hitelesítést és cookie-kat, a JSON-konvenciókat, a hibák ProblemDetails-válaszokká alakítását, az API-dokumentumot, az adatbázis-műveleteket és a RabbitMQ-fogyasztót. A PostgreSQL-t és RabbitMQ-t Testcontainers indítja valódi konténerben, az adatbázisra a migrációk is lefutnak; a RabbitMQ-tesztek izolált virtuális hosttal és jogosultságokkal dolgoznak. Ezek futtatásához Docker szükséges.
- **Kézi ellenőrzés:** ellenőrizhető a fejlesztői Scalar API-felület, a regisztráció/bejelentkezés/kijelentkezés, a munkamenet-frissítés és a játszmaelőzmények lekérése. A sikeres és hibás kéréseket, valamint a lejárt token és munkamenet eseteit is érdemes kipróbálni.

#### 2.13.3 Game-service

- **Unit-tesztek:** Vitesttel ellenőrzik a sakk-szabályokat, az órát, a konfigurációt, a motor-kliens viselkedését, az outbox publikálási logikáját, a játék- és Socket.IO gateway-műveleteket, valamint a hibás események nyugtázását. A külső komponensek egy részét a tesztek helyettesítik, így a szolgáltatás üzleti szabályai gyorsan vizsgálhatók.
- **Redis-integrációs tesztek:** a RedisService tesztjei nem mockolt Redis-klienssel, hanem Testcontainers által indított valódi Redisben futnak. Ezzel az atomi Lua-szkriptek, a több kulcsot érintő állapotváltozások, a párosítás, az órák határideje és az outbox adattárolása is ellenőrizhető. Ezekhez Docker szükséges.
- **Kézi ellenőrzés:** a frontenddel együtt kipróbálható a várólistába lépés és kilépés, két felhasználó párosítása, AI-játszma, szabálytalan és szabályos lépések, feladás, időtúllépés, újracsatlakozás, valamint az eredmény platform-service felé történő továbbítása.

#### 2.13.4 Engine-service

- **Unit- és API-szerződés-tesztek:** pytesttel vizsgálják az egészségügyi végpontot, a bemeneti FEN és a variáns ellenőrzését, a végállás és hibás kérés kezelését, illetve a válasz szerkezetét. A motorfolyamat újraindítását vizsgáló teszt helyettesített folyamatot használ, így a hibakezelés és a korlátok külön is tesztelhetők.
- **Valódi motorral végzett integrációs teszt:** a `test_engine_real.py` tényleges Stockfish-példányt indít, és ellenőrzi, hogy a kezdőállásra adott ajánlott lépés legális. Ez a teszt csak akkor futtatható, ha a Stockfish elérhető, és a `STOCKFISH_PATH` be van állítva; a CI telepíti a motort.
- **Konténeres smoke teszt:** a CI felépíti és elindítja a Docker-képet, megvárja az egészséges állapotot, majd HTTP-kéréssel ellenőrzi, hogy a motor-végpont használható és szabályos lépést ad vissza.
- **Kézi ellenőrzés:** különféle érvényes és érvénytelen FEN-állásokkal tesztelhető a végpont, valamint a motor hibás vagy nem elérhető állapotának kezelése.

#### 2.13.5 Teljes rendszer és manuális tesztelés

Az `infra/scripts/smoke-test.mjs` a Docker Compose-szal elindított teljes rendszert a gateway-en keresztül vizsgálja. Többek között ellenőrzi, hogy betöltődik-e a webes kliens, működnek-e a tokenes védett útvonalak, elérhető-e a platform API, helyesek-e a WebSocket/gateway-hozzáférések, érvényesül-e a rate limit, illetve a RabbitMQ-n publikált befejezett játszma megjelenik-e a felhasználó előzményeiben. Ez rendszerintegrációs smoke teszt, nem helyettesíti a részletes unit- és integrációs teszteket.

A teljes rendszer manuális átvételekor legalább az alábbi forgatókönyvek javasoltak:

1. Regisztráció, bejelentkezés, oldalfrissítés utáni munkamenet-helyreállítás és kijelentkezés.
2. Két külön böngészőben vagy privát munkamenetben belépő felhasználó párosítása, lépések küldése és a másik kliensen megjelenő frissítés ellenőrzése.
3. AI elleni játék, beleértve azt az esetet is, amikor a motor kezd, továbbá több egymást követő lépés ellenőrzése.
4. Matt, patt, döntetlen, feladás és időtúllépés ellenőrzése; annak vizsgálata, hogy a végeredmény mindkét kliensen és a játék előzményeiben is helyesen jelenik-e meg.
5. Böngészőkapcsolat megszakítása és visszaállítása: aktív játszma folytatása, illetve a várakozóból való kikerülés, ha a felhasználó utolsó kapcsolata bontódik.
6. Szolgáltatás- vagy adattároló-hiba esetén a felhasználónak adott visszajelzés, naplók és helyreállás ellenőrzése.
7. A felület ellenőrzése a specifikációban megjelölt böngészőkben: Chrome, Firefox és Edge; eltérő méretű ablakokban és hibás/üres állapotoknál is.

A kézi és böngészőautomatizálási tesztek eredményét, a tesztelt verziót és az esetleges hibákat érdemes a kiadás előtti ellenőrzőlistában rögzíteni. A kézi tesztelés nem váltja ki az automatizált regressziós teszteket.

**A tesztfuttatás fő parancsai:** frontend: `npm test`; game-service: `npm test`; engine-service: `python -m pytest tests -q`; platform-service: `dotnet test`. A game-service Redis-tesztjei, valamint a platform-service integrációs tesztjei Docker-környezetet igényelnek.

<div style="page-break-after: always;"></div>

## 3. Telepítési leírás

### 3.1 Helyi futtatás

A rendszer helyben Docker Compose-zal fut. A rendszerkövetelmények a következők.

- Windowson és macOS-en Docker Desktop, Linuxon Docker Engine, legalább 5.7.0-s Docker Compose-zal.
- Node.js 22.19 vagy újabb a szkriptekhez, valamint Git.
- Szabad 8443-as port a gatewaynek, és a fejlesztői beállítások miatt szabad 5432-es, 5672-es, 6379-es, 8000-es és 15672-es port.
- A konténerek nyugalmi állapotban együtt kb. 650 MB memóriát használnak. A Docker Desktop Windowson 8 GB [38], macOS-en legalább 4 GB memóriát ír elő [39].
- Kb. 2,3 GB szabad lemezterület a képeknek.

A webes kliens a Google Chrome legfrissebb asztali verziójában teljes funkcionalitással, a Mozilla Firefox és a Microsoft Edge asztali változatában pedig kielégítően működik.

Az öt repót egy üres mappába, egymás mellé kell klónozni, mert a fejlesztői Compose fájl a szomszédos mappákból építi a képeket. A repók letöltése és a dev ágra váltás:

```bash
for repo in frontend game-service engine-service platform-service infra; do
  git clone "https://github.com/szoftarch-chess-platform/$repo.git"
  git -C "$repo" switch dev
done
```

A további parancsokat az infra mappában kell futtatni, miután a Docker elindult. A beállítások létrehozása:

```bash
node scripts/dev-setup.mjs
```

A szkript csak azt hozza létre, ami még hiányzik.

- Az `.env` fájlt az `.env.example` alapján, véletlen jelszavakkal. Ez tartalmazza a képcímkéket, a gateway portját és az adattárolók jelszavait. Egy meglévő `.env` fájlhoz csak a hiányzó változókat adja hozzá.
- Az access tokenek aláíró kulcspárját és a gateway számára a nyilvános kulcsot.
- Egy fejlesztői tanúsítványkiadót és egy általa aláírt localhost tanúsítványt a gatewaynek. Ezeket egy konténerben futó OpenSSL készíti, ezért kell már futnia a Dockernek. A kiadó titkos kulcsát a szkript nem menti el, így azzal más tanúsítvány nem írható alá.

Egy kulcs, a tanúsítvány vagy az `.env` fájl megújításához elég törölni a fájlt, és újra lefuttatni a szkriptet.

A böngésző addig figyelmeztet a tanúsítványra, amíg a gép nem bízik a fejlesztői kiadóban. A kiadó felvétele a megbízható kiadók közé Windowson, PowerShellben:

```powershell
Import-Certificate -FilePath secrets\tls\ca.crt -CertStoreLocation Cert:\CurrentUser\Root
```

Ugyanez macOS-en:

```bash
security add-trusted-cert -r trustRoot -k ~/Library/Keychains/login.keychain-db secrets/tls/ca.crt
```

Linuxon a `secrets/tls/ca.crt` fájlt a böngésző tanúsítványbeállításaiban kell tanúsítványkiadóként importálni.

Konténerek építése:

```bash
docker compose build
```

Indítás, amely megvárja, hogy minden konténer egészséges legyen:

```bash
docker compose up -d --wait
```

A rendszer fő útjainak ellenőrzése a gatewayen keresztül:

```bash
node scripts/smoke-test.mjs
```

Ezután a rendszer a https://localhost:8443 címen érhető el. Regisztráció után a felhasználó játszmát indíthat az AI ellenfél ellen, vagy beléphet a párosítási sorba. Két felhasználó közötti játszmához a második felhasználónak egy másik böngészőben vagy egy privát ablakban kell bejelentkeznie, mert egy böngésző fülei ugyanazokat a cookie-kat használják. A befejezett játszma megjelenik az előzmények között, és lépésenként visszajátszható.

Egy szolgáltatás kiadott verziójának futtatásához az `.env` fájlban a szolgáltatás képcímkéjét a verziószámra kell állítani, ekkor a Compose a képet a GitHub Container Registryből tölti le.

Leállítás az adatok megtartásával:

```bash
docker compose down
```

Leállítás az adatok törlésével:

```bash
docker compose down --volumes
```

### 3.2 Telepítés Azure-ba

Az éles környezet egyetlen Azure virtuális gépen fut.

- **Virtuális gép specifikációja:**  
  Egy költséghatékony, burstable teljesítményű `Standard_B2als_v2` méretű Azure Linux VM (2 vCPU AMD EPYC, 4 GiB fizikai memória + 4 GiB swap terület, 30 GB SSD tárhely, Ubuntu 24.04 LTS operációs rendszer). A géphez egy nyilvános IP-cím és a `chess7ed.swedencentral.cloudapp.azure.com` DNS címke tartozik.

- **Konténeres futtatókörnyezet (Docker Compose):**  
  A virtuális gépen a Docker Engine és a Docker Compose futtatja a teljes rendszert a `compose.yaml` fájlból, a GitHub Container Registryben kiadott 1.0.0-s képekkel. A konténerek ugyanazokon a különálló Docker-hálózatokon futnak, mint helyben.

- **Belépési pont:**  
  A hálózati biztonsági csoportban (NSG) a külvilág felé kizárólag az adminisztrációs SSH (port 22) és a HTTPS (port 443) engedélyezett. A 443-as porton az Envoy fogadja a HTTPS- és WSS-forgalmat, így kívülről csak a gatewayen keresztül érhető el a rendszer.

<div style="page-break-after: always;"></div>

## 4. A program készítése során felhasznált eszközök

- **React, React DOM, TypeScript, Vite és React Router**  \
  Felhasználás: a böngészőben futó kliens felületének és útvonalainak megvalósítása, fejlesztése és buildelése.
- **Chakra UI, Emotion, TanStack Query, Zustand, react-chessboard, chess.js és Socket.IO Client** \
  Felhasználás: a felhasználói felület és a sakktábla megjelenítése, a szerveradatok és kliensállapot kezelése, a sakk szabályainak kliensoldali támogatása, valamint a game-service-szel való valós idejű kommunikáció.
- **.NET 10, ASP.NET Core és ASP.NET Core Identity**  \
  Felhasználás: a platform-service HTTP API-jának és felhasználói fiókkezelésének megvalósítása.
- **Entity Framework Core, Npgsql, FluentValidation, JSON Web Token (JWT) és Scalar**  \
  Felhasználás: adatbázis-hozzáférés és migrációk, kérésvalidáció, tokenkezelés, valamint a fejlesztői API-dokumentáció és kipróbálható API-felület biztosítása.
- **Node.js, TypeScript, NestJS, NestJS Config, Express-adapter, Socket.IO, RxJS és reflect-metadata**  \
  Felhasználás: a game-service futtatása és konfigurálása, moduláris felépítése, valamint a játékosok valós idejű eseményeinek kezelése.
- **node-redis (`@redis/client`), Lua, `amqplib` és chess.js**  \
  Felhasználás: az aktív játszmák Redis-állapotának kezelése és atomi Lua-szkriptek futtatása, a RabbitMQ-val történő eseményközvetítés és a sakk szabályainak ellenőrzése.
- **Python, FastAPI, Uvicorn, python-chess és Stockfish**  \
  Felhasználás: az engine-service HTTP API-ja, a sakkállások kezelése és a számítógépes ellenfél lépéseinek kiszámítása.
- **PostgreSQL, Redis és RabbitMQ**  \
  Felhasználás: a felhasználói és játszmaelőzmény-adatok tartós tárolása, az aktív játszmák állapotának kezelése, valamint a szolgáltatások közötti aszinkron eseményközvetítés.
- **Envoy és nginx**  \
  Felhasználás: az Envoy a bejövő forgalom továbbítására és gateway-feladatokra, az nginx a frontend statikus fájljainak kiszolgálására szolgál.
- **Docker, Docker Compose és Docker Buildx**  
  Felhasználás: a szolgáltatások és adattárolók konténerizálása, a helyi rendszer összehangolt futtatása, valamint több processzor-architektúrára készülő képek buildelése.
- **OpenSSL**  
  Felhasználás: a helyi fejlesztői HTTPS-kapcsolathoz szükséges tanúsítványok előállítása egy konténerben.
- **HTTP, WebSocket, AMQP és TLS**  \
  Felhasználás: a szolgáltatások szinkron HTTP-kommunikációja, a valós idejű játékmenet, az üzenetközvetítő elérése és a gateway titkosított elérése.
- **OpenAPI, AsyncAPI és Redocly CLI**  \
  Felhasználás: a HTTP- és eseményalapú szolgáltatási szerződések leírása és lintelése.
- **Mermaid és Markdown**  \
  Felhasználás: a rendszer- és állapotdiagramok, illetve a műszaki dokumentáció elkészítése.
- **Vitest, React Testing Library, Testing Library DOM, jest-dom, user-event, jsdom, pytest, HTTPX és xUnit v3**  \
  Felhasználás: a frontend, a game-service, az engine-service és a platform-service automatizált egység-, komponens- és integrációs tesztelése.
- **Testcontainers és Microsoft Testing Platform** \
  Felhasználás: tesztekhez szükséges Redis-, PostgreSQL- és RabbitMQ-példányok konténeres indítása, illetve a .NET-tesztek futtatása.
- **ESLint, Prettier, TypeScript compiler, .NET SDK, EF Core CLI, pip és npm** \
  Felhasználás: statikus kódellenőrzés, formázás, fordítás/buildelés, adatbázis-migrációk kezelése és függőségek telepítése.
- **GitHub Actions és GitHub Container Registry (GHCR)**  
  Felhasználás: a repók CI-folyamatainak futtatása, valamint a konténerképek buildelése és közzététele.
- **Git és GitHub** \
  Felhasználás: forráskód-verziókezelés, a különálló repók együttműködésének, a pull requesteknek és a CI-folyamatoknak a támogatása.
- **Visual Studio és Visual Studio Code**  \
  Felhasználás: a .NET-es platform-service, a többi szolgáltatás és a dokumentáció fejlesztése, szerkesztése és tesztelése.
- **Notepad és Notepad++**  \
  Felhasználás: egyszerű szöveges fájlok, jegyzetek és konfigurációk megtekintése, illetve szerkesztése.
- **Microsoft Word és Adobe Acrobat (PDF)**  \
  Felhasználás: dokumentumok szerkesztése, illetve PDF-formátumú anyagok megtekintése és kezelése.
- **Google Chrome és Brave**  \
  Felhasználás: a webes kliens és a helyben futó rendszer elérése, valamint a felület böngészőben történő ellenőrzése.
- **GitHub Copilot, Microsoft Copilot, Claude és Gemini** \
  Felhasználás: a fejlesztési és dokumentációs munka támogatása; az előállított kód és szöveg helyességét a fejlesztők ellenőrzik.
- **Microsoft Azure** \
  Felhasználás: az éles környezet virtuális gépének és hálózatának futtatása.

<div style="page-break-after: always;"></div>

## 5. Összefoglalás

A feladatkiírás minden alapfunkcióját megvalósítottuk, vagyis a felhasználók kezelését, az élő játszmát két játékos között a szabályok betartatásával, a korábbi játszmák visszajátszását és a gépi ellenfelet. Az extra funkciók közül a sáncolás, a gyalogátváltoztatás és a sakkóra készült el.

Mindannyiunknak ez volt az első projektje mikroszolgáltatás-architektúrával. A legnehezebb az eleje volt, amikor a nulláról kellett elindulni, és össze kellett gyűjteni a szükséges technológiákat, megtervezni az architektúrát. Miután ezeket eldöntöttük, a fejlesztés már jóval könnyebben haladt.

A mikroszolgáltatások miatt a feladatokat könnyű volt szétosztani, mert mindenki a saját, általa választott szolgáltatásán dolgozhatott. A szolgáltatások közötti szerződéseket még a fejlesztés előtt megírtuk, ami jelentősen megkönnyítette a párhuzamos munkát. Az alapos tervezés, annak dokumentációja és a szerződések elkészítése kifizetődőnek bizonyult, mert az alkalmazás már az első összeállításkor is gördülékenyen működött. Docker Compose-zal bárki egyetlen paranccsal elindíthatta a teljes rendszert. 

Egy monolitikus alkalmazáshoz képest a mikroszolgáltatás architektúra több fejlesztési erőfeszítést is igényelt, külön kellett gondoskodni az API gatewayről, az üzenetközvetítőről, a hitelesítésről és több adattárolóról. Egy ilyen rendszer tervezése és elkészítése, továbbá a valós idejű és elosztott működés implementálása is értékes tapasztalat volt.

Az elkészült rendszer alapja könnyen bővíthető. A következő fejezetben leírt Élő-pontszámot például egy új szolgáltatás számolhatná a befejezett játszmák eseményeiből, a game-service módosítása nélkül.

<div style="page-break-after: always;"></div>

## 6. Továbbfejlesztési lehetőségek

- **Szűrés a játszmaelőzményekben:** ellenfélre, eredményre, játékmódra és időszakra. A `GET /api/games` ehhez új, opcionális paramétereket kapna.
- **Élő közvetítés:** egy megosztható linken bárki nézhetné a játszmát.
- **Élő-pontszám [40] és ehhez igazodó párosítás:** a pontszámot egy új fogyasztó számolná a `game.finished.v1` eseményekből, a game-service módosítása nélkül.
- **Barátok és kihívás:** keresés név alapján, barátlista a platform-service-ben, és egy barát közvetlen kihívása a game-service új Socket.IO-eseményeivel.
- **Új játékmódok:** például Chess960. A szerződések már tartalmazzák a játékváltozatot és az időkontrollt, a szabálykönyvtárnak és a motornak kell támogatnia az új módot.
- **Aszinkron játszmák:** napok egy lépésre, egyszerre több játszma. A játszmák tartós adatbázisba kerülnének, a játékost pedig értesíteni lehetne a lépéséről.
- **Központi naplózás és monitorozás:** a szolgáltatások a konténerek standard kimenetére naplóznak, központi naplógyűjtés és monitorozás nincs. A naplók egy helyre gyűjtése, a metrikák és a riasztások, például az Azure Monitorral, gyorsítanák a hibák felderítését.

A bővítéseket segíti, hogy a szerződések kompatibilisen bővíthetők, a befejezett játszmák eseményére új fogyasztó építhető, a szolgáltatások pedig egymástól függetlenül fejleszthetők.

<div style="page-break-after: always;"></div>

## 7. Hivatkozások

[1] A C4 modell honlapja\
<https://c4model.com/>

[2] A React honlapja\
<https://react.dev/>

[3] A NestJS dokumentációja, WebSocket gatewayek\
<https://docs.nestjs.com/websockets/gateways>

[4] A chess.js könyvtár\
<https://github.com/jhlywa/chess.js>

[5] A python-chess könyvtár dokumentációja\
<https://python-chess.readthedocs.io/>

[6] A Stockfish sakkmotor honlapja\
<https://stockfishchess.org/>

[7] A FastAPI dokumentációja\
<https://fastapi.tiangolo.com/>

[8] Az ASP.NET Core dokumentációja\
<https://learn.microsoft.com/aspnet/core/>

[9] The Twelve-Factor App, a build, a kiadás és a futtatás szétválasztása\
<https://www.12factor.net/build-release-run>

[10] Microsoft Azure Architecture Center, a gateway offloading minta\
<https://learn.microsoft.com/azure/architecture/patterns/gateway-offloading>

[11] Az Envoy jwt_authn szűrőjének dokumentációja\
<https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/jwt_authn_filter>

[12] Az Envoy local rate limit szűrőjének dokumentációja\
<https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/local_rate_limit_filter>

[13] A Supabase Auth rate limitjei\
<https://supabase.com/docs/guides/auth/rate-limits>

[14] Az ASP.NET Core Identity beállításai\
<https://learn.microsoft.com/aspnet/core/security/authentication/identity-configuration?view=aspnetcore-10.0>

[15] dotnet/dotnet-docker 4300-as issue, health check a shell nélküli képekben\
<https://github.com/dotnet/dotnet-docker/issues/4300>

[16] Robert C. Martin, The Clean Architecture\
<https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html>

[17] A FluentValidation dokumentációja\
<https://docs.fluentvalidation.net/>

[18] RFC 9457, Problem Details for HTTP APIs\
<https://www.rfc-editor.org/rfc/rfc9457>

[19] microservices.io, a database per service minta\
<https://microservices.io/patterns/data/database-per-service>

[20] Az Npgsql EF Core szolgáltató dokumentációja\
<https://www.npgsql.org/efcore/>

[21] A PostgreSQL verziózási szabályai\
<https://www.postgresql.org/support/versioning/>

[22] Stack Overflow Developer Survey 2025, technológiák\
<https://survey.stackoverflow.co/2025/technology>

[23] Az EF Core migrációinak alkalmazása\
<https://learn.microsoft.com/ef/core/managing-schemas/migrations/applying>

[24] OpenAPI Specification 3.1\
<https://spec.openapis.org/oas/v3.1.1.html>

[25] AsyncAPI Specification 3.1.0\
<https://www.asyncapi.com/docs/reference/specification/v3.1.0>

[26] A Redocly CLI\
<https://github.com/Redocly/redocly-cli>

[27] Martin Fowler, Tolerant Reader\
<https://martinfowler.com/bliki/TolerantReader.html>

[28] RFC 3339, Date and Time on the Internet\
<https://www.rfc-editor.org/rfc/rfc3339>

[29] Forsyth–Edwards-jelölés, Chess Programming Wiki\
<https://www.chessprogramming.org/Forsyth-Edwards_Notation>

[30] A UCI protokoll, Chess Programming Wiki\
<https://www.chessprogramming.org/UCI>

[31] A Socket.IO dokumentációja, események nyugtázással\
<https://socket.io/docs/v4/emitting-events/#acknowledgements>

[32] Hálózatok a Docker Compose-ban\
<https://docs.docker.com/compose/how-tos/networking/>

[33] A Compose fájl referenciája, a szolgáltatások beállításai\
<https://docs.docker.com/reference/compose-file/services/>

[34] microservices.io, a transactional outbox minta\
<https://microservices.io/patterns/data/transactional-outbox>

[35] RFC 9562, Universally Unique IDentifiers\
<https://www.rfc-editor.org/rfc/rfc9562>

[36] Az EF Core 8 újdonságai, értékobjektumok komplex típusokkal\
<https://learn.microsoft.com/ef/core/what-is-new/ef-core-8.0/whatsnew#value-objects-using-complex-types>

[37] PostgreSQL 18, több index kombinálása\
<https://www.postgresql.org/docs/18/indexes-bitmap-scans.html>

[38] A Docker Desktop telepítése Windowsra\
<https://docs.docker.com/desktop/setup/install/windows-install/>

[39] A Docker Desktop telepítése macOS-re\
<https://docs.docker.com/desktop/setup/install/mac-install/>

[40] Élő-pontrendszer, Wikipédia\
<https://hu.wikipedia.org/wiki/Élő-pontrendszer>
