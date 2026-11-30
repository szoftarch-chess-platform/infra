<style>
/* Felső margó növelése a PDF-ben */
@page {
  margin-top: 15mm;
  margin-bottom: 15mm;
}

/* Kódblokkokra ráfekvő elemek elrejtése a másolhatóságért */
.run-icon,
.code-block,
.code-fence-highlighter-copy-button,
.code-fence-highlighter-copy-button-icon {
  display: none !important;
  visibility: hidden !important;
  pointer-events: none !important;
  width: 0 !important;
  height: 0 !important;
  margin: 0 !important;
  padding: 0 !important;
}

/* Kódblokkok világos, olvasható és másolható megjelenése */
pre,
pre.code-fence,
.code-fence {
  background-color: #f6f8fa !important;
  border: 1px solid #d0d7de !important;
  border-radius: 6px !important;
  padding: 12px 16px !important;
  color: #1f2328 !important;
  break-inside: avoid !important;
  page-break-inside: avoid !important;
  white-space: pre-wrap !important;
  word-break: break-all !important;
  user-select: text !important;
  -webkit-user-select: text !important;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}

pre code,
pre.code-fence code,
pre span,
code span {
  font-family: inherit !important;
  background-color: transparent !important;
  color: #1f2328 !important;
  text-shadow: none !important;
  user-select: text !important;
  -webkit-user-select: text !important;
}

/* Inline kód (`...`) diszkrét kiemelése */
:not(pre) > code {
  color: #1f2328 !important;
  background-color: #f6f8fa !important;
  border: 1px solid #edf0f2 !important;
  padding: 0.15em 0.35em !important;
  border-radius: 4px !important;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}

/* Képek és képaláírások középre igazítása */
p > img:only-child,
p:has(> img:only-child) {
  display: block;
  margin-left: auto !important;
  margin-right: auto !important;
  text-align: center !important;
}

p > em:only-child,
p:has(> em:only-child) {
  display: block;
  text-align: center !important;
  font-size: 0.9em !important;
  color: #57606a !important;
}
</style>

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

- [1. A rendszer célja, funkciói és környezete](#1-a-rendszer-célja-funkciói-és-környezete)
  - [1.1 Feladatkiírás](#11-feladatkiírás)
  - [1.2 A rendszer által biztosítandó funkciók](#12-a-rendszer-által-biztosítandó-funkciók)
  - [1.3 A program környezete](#13-a-program-környezete)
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
  - [2.4 Fő folyamatok](#24-fő-folyamatok)
    - [2.4.1 Bejelentkezés és hitelesített kérés](#241-bejelentkezés-és-hitelesített-kérés)
    - [2.4.2 Párosítás és élő játszma két játékos között](#242-párosítás-és-élő-játszma-két-játékos-között)
    - [2.4.3 Játszma a gépi ellenfél ellen](#243-játszma-a-gépi-ellenfél-ellen)
    - [2.4.4 A befejezett játszma átadása és mentése](#244-a-befejezett-játszma-átadása-és-mentése)
    - [2.4.5 Játszmaelőzmények és visszajátszás](#245-játszmaelőzmények-és-visszajátszás)
  - [2.5 Az élő játszma állapotai és szabályai](#25-az-élő-játszma-állapotai-és-szabályai)
  - [2.6 Adat- és adatbázisterv](#26-adat--és-adatbázisterv)
    - [2.6.1 Az EF Core leképzései](#261-az-ef-core-leképzései)
    - [2.6.2 Az adatbázis entitás-relációs diagramja](#262-az-adatbázis-entitás-relációs-diagramja)
    - [2.6.3 A program objektummodellje](#263-a-program-objektummodellje)
    - [2.6.4 Entitások](#264-entitások)
    - [2.6.5 A futó játszmák adatmodellje (Redis)](#265-a-futó-játszmák-adatmodellje-redis)
  - [2.7 GUI-terv](#27-gui-terv)
    - [2.7.1 Navigáció és átirányítások](#271-navigáció-és-átirányítások)
    - [2.7.2 Bejelentkezés és regisztráció](#272-bejelentkezés-és-regisztráció)
    - [2.7.3 Lobby](#273-lobby)
    - [2.7.4 Játszma](#274-játszma)
    - [2.7.5 Játszmaelőzmények](#275-játszmaelőzmények)
    - [2.7.6 Visszajátszás](#276-visszajátszás)
    - [2.7.7 Témák](#277-témák)
  - [2.8 Telepítési diagram](#28-telepítési-diagram)
    - [2.8.1 Helyi futtatás (Docker Compose)](#281-helyi-futtatás-docker-compose)
    - [2.8.2 Éles környezet (Azure)](#282-éles-környezet-azure)
  - [2.9 Hitelesítés és biztonság](#29-hitelesítés-és-biztonság)
    - [2.9.1 Bejelentkezés és tokenek](#291-bejelentkezés-és-tokenek)
    - [2.9.2 Jelszavak, jogosultságok és bemenetek](#292-jelszavak-jogosultságok-és-bemenetek)
  - [2.10 Hibakezelés és hibatűrés](#210-hibakezelés-és-hibatűrés)
    - [2.10.1 Megszakadt kapcsolat és oldal-újratöltés](#2101-megszakadt-kapcsolat-és-oldal-újratöltés)
    - [2.10.2 A sakkmotor lassulása vagy hibája](#2102-a-sakkmotor-lassulása-vagy-hibája)
    - [2.10.3 A befejezett játszma átadásának hibái](#2103-a-befejezett-játszma-átadásának-hibái)
    - [2.10.4 A game-service vagy a Redis újraindulása](#2104-a-game-service-vagy-a-redis-újraindulása)
    - [2.10.5 Elutasított események a kliensen](#2105-elutasított-események-a-kliensen)
  - [2.11 Skálázhatóság](#211-skálázhatóság)
    - [2.11.1 A szolgáltatások horizontális skálázhatósága](#2111-a-szolgáltatások-horizontális-skálázhatósága)
    - [2.11.2 Szűk keresztmetszetek és kezelésük](#2112-szűk-keresztmetszetek-és-kezelésük)
    - [2.11.3 Kapacitástervezés a követelményspecifikációhoz](#2113-kapacitástervezés-a-követelményspecifikációhoz)
    - [2.11.4 Skálázás az éles felhőkörnyezetben](#2114-skálázás-az-éles-felhőkörnyezetben)
  - [2.12 A nem funkcionális követelmények teljesítése](#212-a-nem-funkcionális-követelmények-teljesítése)
  - [2.13 Tesztelés](#213-tesztelés)
    - [2.13.1 Webes kliens (frontend)](#2131-webes-kliens-frontend)
    - [2.13.2 platform-service](#2132-platform-service)
    - [2.13.3 game-service](#2133-game-service)
    - [2.13.4 engine-service](#2134-engine-service)
    - [2.13.5 Teljes rendszer és kézi tesztelés](#2135-teljes-rendszer-és-kézi-tesztelés)
- [3. Telepítési leírás](#3-telepítési-leírás)
- [4. A program készítése során felhasznált eszközök](#4-a-program-készítése-során-felhasznált-eszközök)
- [5. Összefoglalás](#5-összefoglalás)
- [6. Továbbfejlesztési lehetőségek](#6-továbbfejlesztési-lehetőségek)
- [7. Hivatkozások](#7-hivatkozások)

<div style="page-break-after: always;"></div>

## 1. A rendszer célja, funkciói és környezete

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

A rendszer célja, hogy a felhasználók böngészőből, valós időben játszhassanak sakkjátszmákat egy másik felhasználó vagy a gépi ellenfél ellen, és később visszanézhessék a lejátszott játszmáikat. A feladatkiírás extra funkciói közül a sáncolást és a gyalogátváltoztatást valósítottuk meg, a követelményspecifikáció extra funkciói közül pedig a sakkórát és a sakktábla többféle megjelenítését.

A felhasználó ezeket a funkciókat éri el a felületen.

- **Felhasználói fiók**
  - regisztráció felhasználónévvel, e-mail-címmel és jelszóval
  - bejelentkezés felhasználónévvel és jelszóval
  - kijelentkezés
- **Két játékmód**
  - élő játszma egy másik, szintén ellenfelet kereső felhasználó ellen
  - játszma a gépi ellenfél ellen
- **A játszma lejátszása**
  - a színeket mindkét játékmódban véletlenszerűen sorsolja a rendszer
  - egy felhasználónak egyszerre csak egy játszmája lehet
  - a lépések az interaktív táblán történnek, ahol egy bábu kiválasztásakor a tábla kiemeli a szabályos lépéseit
  - a sakk minden szabálya érvényes, a sáncolás, az en passant ütés és a gyalogátváltoztatás is
  - a sakkóra mindkét játékosnak 10 percet ad a teljes játszmára, és mindkét játékosnál szinkronban jár
  - a játszmát bármikor fel lehet adni
  - megszakadt kapcsolat vagy az oldal újratöltése után a játszma ott folytatódik, ahol abbamaradt
- **A játszma vége**
  - győzelem matt, feladás vagy az ellenfél idejének lejárta esetén
  - döntetlen patt, háromszori ismétlés, az ötvenlépéses szabály vagy anyaghiány miatt, és bizonyos esetekben az idő lejártakor
  - megszakadás, ha a gépi ellenfél nem válaszol
- **Korábbi játszmák**
  - a játszmák listájában látható az ellenfél, a szín, az eredmény és a dátum
  - egy játszma megnyitásakor látható a lépéslistája, és a lépések a táblán lépésenként visszajátszhatók
- **Megjelenés**
  - zöld és barna színtéma a felülethez és a sakktáblához

A funkciókat és a szereplőket az alábbi use-case diagram foglalja össze. A Vendég csak regisztrálni és bejelentkezni tud, a többi funkciót a bejelentkezett Felhasználó éri el.

![A rendszer use-case diagramja](images/use-case.svg)

*A rendszer use-case diagramja*

<div style="break-after: page; page-break-after: always;"></div>

### 1.3 A program környezete

A rendszer webalkalmazás, amelyet a felhasználó telepítés nélkül, asztali böngészőből ér el. A webes kliens a Google Chrome legfrissebb asztali verziójában teljes funkcionalitással, a Mozilla Firefox és a Microsoft Edge asztali változatában pedig kielégítően működik.

A kiszolgáló komponensek Docker-konténerekben futnak, így bármely gépen futtathatók, amelyen a Docker elérhető. Fejlesztéskor a teljes rendszer egy gépen fut Docker Compose-zal, az éles környezet pedig egy Microsoft Azure virtuális gépen. A rendszer futás közben egyetlen külső szolgáltatástól sem függ, és minden futó komponense ingyenes, nyílt forráskódú szoftver.

<div style="page-break-after: always;"></div>

## 2. Megvalósítás

A fejezet bemutatja a rendszer architektúráját, a komponenseit és a köztük lévő interfészeket, a fő folyamatokat és a játszma állapotait, az adatmodellt és a felhasználói felületet, a telepítést, majd a biztonság, a hibatűrés, a skálázhatóság, a nem funkcionális követelmények és a tesztelés megoldásait.

### 2.1 Architektúra

A rendszert mikroszolgáltatás-architektúrában valósítottuk meg. A felbontás fő célja, hogy a valós idejű játékot és a nagy gépigényű sakkmotort leválasszuk a kevésbé kritikus funkcióktól, például a felhasználókezeléstől és a játszmaelőzményektől. Így a gépi ellenfél a többi szolgáltatástól függetlenül skálázható, és a futó játszmák akkor is folytatódnak, ha a felhasználókat kezelő szolgáltatás éppen nem érhető el. A komponensek technológiáját a feladatukhoz választottuk.

Egy monolit egyszerűbb lett volna, mert nem kellene hozzá gateway, üzenetközvetítő és szolgáltatások közötti szerződés. A sakkmotor és a valós idejű kapcsolatok azonban ugyanazokon az erőforrásokon osztoznának a felhasználókezeléssel, és a rendszert csak egészében lehetne skálázni.

A rendszer négy saját fejlesztésű komponensből, egy API gatewayből és három adattárolóból áll. A folyamatban lévő játszmákat a game-service vezeti, és az állapotukat a Redisben tartja. A gépi ellenfél lépéseit az engine-service számítja. A felhasználói fiókokat, a munkameneteket és a befejezett játszmákat a platform-service kezeli, és a PostgreSQL-ben tárolja, a befejezett játszmákat pedig a RabbitMQ juttatja el hozzá a game-service-től. A böngészőben futó React alkalmazás fájljait a frontend szolgálja ki, és a böngésző minden kérése az Envoy API gatewayen keresztül érkezik. A konténereket és a köztük lévő kapcsolatokat a C4 modell [[1]](#ref-1) konténerszintjén az alábbi ábra mutatja.

```mermaid
%%{init: {'theme': 'default'}}%%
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

A kódtárak a polyrepo elvet követik, vagyis minden telepítési egységnek saját Git-repója van a szoftarch-chess-platform GitHub-szervezetben.

| Repó | Tartalom |
|---|---|
| frontend | a React alkalmazás |
| game-service | a NestJS játékszolgáltatás |
| engine-service | a Python AI szolgáltatás |
| platform-service | az ASP.NET Core platformszolgáltatás |
| infra | a Docker Compose fájlok, a gateway konfigurációja, a szkriptek, a szolgáltatások közötti szerződések és a rendszer dokumentációja |

Minden szolgáltatás a saját repójának CI-folyamatában építi a konténerképét, és egy verziócímkénél feltölti a GitHub Container Registrybe. Az infra repó Compose fájljai ezekre a képekre hivatkoznak, fejlesztéskor pedig a szomszédos mappákba klónozott repókból is építhetnek. Így egy verzió képét egyszer építjük, és mindenhol ugyanazt futtatjuk, ahogy a Twelve-Factor App [[2]](#ref-2) a build, a kiadás és a futtatás szétválasztásáról írja.

### 2.2 Komponensek

Az alfejezetek a komponensek célját, felelősségeit, a választott technológiát és annak indoklását, a belső felépítésüket és a megjelenésüket a kódban mutatják be.

#### 2.2.1 API gateway (Envoy)

Célja, hogy a böngésző egyetlen címen érje el a rendszer minden részét, vagyis a frontend statikus fájljait, a platform-service REST API-ját és a game-service WebSocket-kapcsolatait. Mivel minden egy originről érkezik, CORS-ra nincs szükség. A gateway az access tokeneket is ellenőrzi, így ezt a logikát nem kell C#-ban és TypeScriptben is megírni, és egy érvénytelen kérés el sem jut a szolgáltatásokig. Ez a gateway offloading minta [[3]](#ref-3).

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

Az access tokent az Envoy `jwt_authn` szűrője [[4]](#ref-4) ellenőrzi. A tokent a `__Host-access-token` cookie-ból vagy az `Authorization` fejlécből olvassa, és ellenőrzi az ES256 aláírást, a kiállítót, a célközönséget és a lejáratot. A nyilvános kulcsot egy helyi fájlból olvassa, így indításkor sem függ a platform-service-től. Érvényes token esetén a token `sub` claimjét az `x-user-id`, a `preferred_username` claimjét pedig az `x-user-name` fejlécbe teszi, és a szolgáltatások ebből a két fejlécből tudják meg, ki a felhasználó. Ezeket a fejléceket a gateway minden beérkező kérésből eltávolítja, ezért a kliens nem tudja hamisítani őket.

Két rövid Lua-szkript ellenőrzi a kérések originjét. Egy másik originről érkező WebSocket-kézfogást és adatot módosító API-kérést a gateway 403-as válasszal elutasít. Ehhez a böngésző által beállított `Sec-Fetch-Site` és `Origin` fejlécet vizsgálja, amelyet egy weboldal nem tud megváltoztatni. Ez véd a CSRF-támadások ellen, amelyekben egy idegen oldal a felhasználó cookie-jaival küldene kérést.

A bejelentkezési kísérleteket a gateway token bucket algoritmussal [[5]](#ref-5) korlátozza, amelyben minden kliens IP-címnek saját vödre van. Egy vödörben legfeljebb 30 token fér el, és 2 másodpercenként egy új token kerül bele, így egy címről egyszerre 30 kísérlet lehetséges, utána 2 másodpercenként egy. A korlátot túllépő kérés 429-es választ kap, és nem jut el a platform-service-hez. Az értékek a Supabase jelszavas bejelentkezésének alapértelmezéseit követik [[6]](#ref-6), így egy elgépelt jelszó vagy több, egy NAT mögötti felhasználó sem ütközik a korlátba. A korlátozás az origin ellenőrzése után következik, így egy idegen oldal a látogatói böngészőjéből küldött kérésekkel sem tudja elhasználni a látogatók kísérleteit. Felhasználónkénti korlát szándékosan nincs, mert a rendszerben nincs fiók-helyreállítás, így egy zárolás véglegesen kizárná a felhasználót, és bárki kizárhatna bárkit. A korlát címenként számol, így a több címről érkező próbálkozásokat nem fogja össze.

A WebSocket-útvonalakon a kérés időkorlátja ki van kapcsolva, a tétlenségi időkorlát pedig az alapértelmezett 5 perc helyett egy óra, így egy hosszú játszma kapcsolata sem szakad meg. Végül minden kérésről egy naplósort ír a konténer standard kimenetére.

A választott technológia az Envoy Proxy 1.40 a hivatalos konténerképből, statikus YAML-konfigurációval. Azért választottuk, mert ingyenesen és beépítve tudja mindazt, amire szükségünk van. A JWT-ellenőrző szűrője cookie-ból is olvassa a tokent, helyi kulcsfájllal is működik, útvonalanként beállítható, és a claimeket fejlécekbe tudja tenni. Emellett IP-címenkénti rate limitinget, terheléselosztást, hibatűrési eszközöket, például circuit breakert és újrapróbálkozást, valamint részletes statisztikákat kínál. Csak konfigurációból áll, így nincs saját kódja, és aktív CNCF-projekt.

A legtöbb népszerű alternatívánál a JWT-ellenőrzés fizetős. A Traefik JWT-middleware-e csak a fizetős Traefik Hubban, az NGINX JWT-modulja csak a kereskedelmi NGINX Plusban érhető el, a Kong nyílt forrású változata pedig a 3.10-es verzió óta licenc nélkül nem használható. A .NET-alapú YARP technikailag megfelelő lett volna, de saját C#-kódot és külön projektet igényelt volna, és kevesebb beépített hibatűrést ad.

A belső felépítését tekintve az Envoy egy kérést egymás után következő szűrőkön vezet át, ezt mutatja az alábbi ábra. Minden szűrő csak azokon az útvonalakon fut, amelyek bekapcsolják, így a rate limit csak a bejelentkezésen, a JWT-ellenőrzés pedig csak a kötelező tokenes útvonalakon működik.

```mermaid
%%{init: {'theme': 'default'}}%%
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

Megjelenése a kódban az infra repó `envoy/envoy.yaml` fájlja. Az Envoy adminisztrációs felülete csak a konténeren belül figyel, és csak a health check használja.

#### 2.2.2 Webes kliens (frontend)

Célja, hogy a felhasználó böngészőből érje el a rendszer minden funkcióját. A felelősségei a következők.

- Megjeleníti az oldalakat, és a bejelentkezéstől függően engedi vagy irányítja át a felhasználót.
- A platform-service REST API-ján kezeli a fiókot, és lekéri a játszmaelőzményeket.
- A game-service-szel Socket.IO-kapcsolatot tart, amíg a felhasználó be van jelentkezve, és ennek eseményeiből vezeti az élő játszma állapotát.
- Megjeleníti a sakktáblát, kiemeli a kiválasztott bábu szabályos lépéseit, és elküldés előtt ellenőrzi a lépést.
- Visszajátssza a befejezett játszmákat.

A választott technológia a React 19 [[7]](#ref-7) TypeScripttel és a Vite build-eszközzel. A React komponensekből építi fel a felületet, így a sakktábla, a sakkóra és a játszmalista önálló, újrahasznosítható részek, és a sakktáblához kész React-komponens is elérhető. Az alkalmazás SPA, így az oldalak közötti váltás nem tölti újra az oldalt, és a felület a szervertől érkező eseményekre azonnal frissül. A fő könyvtárakat az alábbi táblázat mutatja.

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
%%{init: {'theme': 'default'}}%%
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

Az access tokeneket maga nem ellenőrzi, és csak a gatewayen keresztül érhető el.

A választott technológia a .NET 10 és az ASP.NET Core [[8]](#ref-8). A C# erős típusossága és a keretrendszer beépített OpenAPI-támogatása pontosan leírt REST API-t ad. A szolgáltatás fő könyvtárait és a szerepüket az alábbi táblázat mutatja.

| Könyvtár | Felhasználás |
|---|---|
| ASP.NET Core | a webes keretrendszer, controller alapú API |
| Entity Framework Core 10 az Npgsql szolgáltatóval | az adatbázis elérése és a migrációk |
| ASP.NET Core Identity | a felhasználói fiókok tárolása és a jelszavak hashelése |
| FluentValidation | a bemenetek validálása |
| Microsoft.IdentityModel.JsonWebTokens | az access tokenek aláírása |
| RabbitMQ.Client | a befejezett játszmák fogadása |
| a beépített OpenAPI és a Scalar | az API kipróbálható leírása fejlesztői módban |

Az ASP.NET Core Identity [[9]](#ref-9) végpontjait és cookie-jait nem használjuk, mert a tokeneket a szolgáltatás maga adja ki. A JWT-könyvtár ES256 aláírást ír, és kiszámítja a kulcs ujjlenyomatát, így a szolgáltatásnak nincs saját kriptográfiai kódja. A RabbitMQ-t a hivatalos kliensen keresztül, üzenetkezelő könyvtár nélkül használjuk, mert az üzenetek borítékát a szerződés rögzíti, egy olyan könyvtár pedig, mint a MassTransit, a saját borítékát és elnevezéseit hozná.

A konténerkép a Microsoft shell és csomagkezelő nélküli, úgynevezett chiseled képére épül, és a szolgáltatás nem root felhasználóként fut. Mivel a képben curl sincs, a health checket egy kis .NET konzolalkalmazás végzi, amely a kép része, ahogy a .NET csapata is javasolja [[10]](#ref-10).

A belső felépítése a Clean Architecture [[11]](#ref-11) elvét követi négy projektben. A belső rétegek nem ismerik a külsőket, ezt a projektreferenciák biztosítják, így a fordító ellenőrzi a függőségi szabályt. Az Application réteg portokat, vagyis interfészeket definiál, a külső rétegek pedig ezeket valósítják meg, és a függőséginjektálás köti össze őket. A rétegeket és a kapcsolataikat az alábbi ábra mutatja.

```mermaid
%%{init: {'theme': 'default'}}%%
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

Az Infrastructure réteg valósítja meg a portokat. Itt van a `PlatformDbContext`, amely egyben a Unit of Work, a két repository, az entitáskonfigurációk és a migrációk, az Identity felhasználótípusa és tárolója, valamint az access tokeneket aláíró osztály. Itt fut két háttérfolyamat is. A `GameFinishedConsumer` a RabbitMQ-ból egyesével fogadja és rögzíti a befejezett játszmákat, az `ExpiredSessionCleanup` pedig rendszeresen törli a lejárt refresh tokeneket és munkameneteket. Megjelenése a kódban a `PlatformService.Infrastructure` projekt.

Az Api réteg tartalmazza a controllereket, a gateway fejléceiből dolgozó hitelesítést, a hibakezelést és a kérésfeldolgozási láncot. A `Program.cs` a composition root, amely csak a rétegek egy-egy regisztráló metódusát hívja, és beállítja a middleware-ek sorrendjét. Megjelenése a kódban a `PlatformService.Api` projekt.

A health probe a rétegeken kívül álló kis konzolalkalmazás, amely semmilyen projektre nem hivatkozik. Megjelenése a kódban a `PlatformService.HealthProbe` projekt.

A rétegek a klasszikus N-rétegű bontásnak az alábbiak szerint felelnek meg. A lényeges különbség, hogy az N-rétegű felépítésben az üzleti logika függ az adathozzáférési rétegtől, itt viszont az Infrastructure függ az Application rétegtől, és az üzleti logika csak a saját portjait ismeri.

| Clean Architecture réteg | Az N-rétegű megfelelője |
|---|---|
| Domain | az adatdefiníciók és az üzleti szabályok |
| Application | az üzleti logikai réteg |
| Infrastructure | az adathozzáférési réteg és a külső rendszerek elérése |
| Api | a felhasználói felület helyett a HTTP API |

Egy kérés a szolgáltatáson belül az alábbi middleware-eken halad át, ebben a sorrendben.

```mermaid
%%{init: {'theme': 'default'}}%%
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

A bemeneteket a FluentValidation [[12]](#ref-12) ellenőrzi az Application rétegben, minden kérés- és parancstípushoz saját validátor tartozik, és egy use case első lépése mindig a validálás. A fiókok szabályai és a hibaüzenetek szövege ugyanazok, mint a frontenden. A jelszó és az e-mail-cím hosszát a frontend és a szolgáltatás is Unicode kódpontokban számolja, így ugyanarra a szövegre ugyanazt a hosszt kapják. A befejezett játszma eseményének validátora a szerződés szabályait ellenőrzi, például hogy minden lépés UCI-jelölésű.

Minden hiba RFC 9457 szerinti ProblemDetails [[13]](#ref-13) formában, `application/problem+json` tartalomtípussal érkezik a kliensnek. A kivételeket egyetlen kivételkezelő alakítja át, és minden hibaválasz tartalmaz egy `traceId` és egy `correlationId` mezőt. A fő esetek a következők.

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

#### 2.2.4 game-service (NestJS)

Célja, hogy vezesse a folyamatban lévő játszmákat a párosítástól a játszma végéig. A felelősségei a következők.

- Párosítja a véletlen ellenfelet kereső felhasználókat, és elindítja a gépi ellenfél elleni játszmákat.
- Socket.IO-kapcsolatot tart a kliensekkel, és a játszma eseményeit a felhasználó minden kapcsolatára elküldi.
- Ellenőrzi a lépéseket, és felismeri a játszma végét.
- Méri a játékosok idejét, és lezárja azokat a játszmákat, amelyekben lejárt egy óra.
- Elkéri a gépi ellenfél lépéseit az engine-service-től.
- A befejezett játszmákat eseményként átadja a RabbitMQ-nak.

A választott technológia a NestJS 12 [[14]](#ref-14) keretrendszer Node.js-en, TypeScriptben. A Node.js eseményvezérelt, nem blokkoló I/O-modellje sok egyidejű, hosszan élő kapcsolatot kevés erőforrással szolgál ki, egy élő játszma pedig szinte csak ilyen munkából áll, vagyis a kliensek, a Redis és a sakkmotor válaszára való várakozásból. A NestJS beépítve támogatja a Socket.IO-alapú WebSocket-kapcsolatokat, függőséginjektálással köti össze az osztályokat, és modulokba szervezi a kódot. A fő könyvtárakat az alábbi táblázat mutatja.

| Könyvtár | Felhasználás |
|---|---|
| NestJS 12 a Socket.IO-adapterével | a keretrendszer és a WebSocket-gateway |
| Socket.IO 4 | a kapcsolat a kliensekkel |
| chess.js 1.4 | a sakk szabályai |
| node-redis 6 | a Redis elérése és a Lua-szkriptek futtatása |
| amqplib | az események küldése a RabbitMQ-ba |
| NestJS Config | a beállítások beolvasása |

A sakk szabályait a chess.js [[15]](#ref-15) könyvtár ellenőrzi. Mivel a frontend is TypeScriptben készül, a kliens ugyanezt a könyvtárat használja, így a kliensen kiemelt szabályos lépések pontosan azok, amelyeket a szerver elfogad. A lépés szabályosságáról viszont mindig a game-service dönt.

A belső felépítését az alábbi ábra mutatja.

```mermaid
%%{init: {'theme': 'default'}}%%
flowchart TD
    clients(["Böngészők"])
    gateway["<b>GameGateway</b><br/>a kliensek eseményei és a nyugták"]
    clock["<b>ClockService</b><br/>a lejárt határidők, másodpercenként"]
    service["<b>GameService</b><br/>párosítás, lépések, feladás,<br/>a játszma lezárása"]
    rules["<b>ChessRules</b><br/>a sakk szabályai a chess.js-sel"]
    engineClient["<b>EngineClient</b><br/>a gépi lépés kérése"]
    redisService["<b>RedisService</b><br/>a játszmák Lua-szkriptekkel"]
    outbox["<b>OutboxPublisher</b><br/>az outbox továbbítása"]
    redis[("Redis")]
    engine["engine-service"]
    mq[["RabbitMQ"]]

    clients -.->|"Socket.IO"| gateway
    gateway --> service
    clock --> service
    clock --> redisService
    service --> rules
    service --> engineClient
    service --> redisService
    outbox --> redisService
    engineClient -.-> engine
    redisService -.-> redis
    outbox -.-> mq
```

*A game-service moduljai. A folytonos nyilak hívások, a szaggatott nyilak hálózati kapcsolatok.*

Megjelenése a kódban a game-service repó `src` mappája, ahol minden modulnak saját almappája van. A sakkszabályok és a szerződések típusai a `domain`, a beállítások és azok ellenőrzése a `config` mappában vannak.

#### 2.2.5 engine-service (Python)

Célja, hogy kiszámítsa a gépi ellenfél következő lépését egy adott állásra. A felelősségei a következők.

- Ellenőrzi a kapott állást és a játékváltozatot.
- A Stockfish motorral kiszámítja a soron következő fél lépését.

A szolgáltatás nem tárol játszmaállapotot, nem módosítja a játszmát, és nem kommunikál közvetlenül a böngészővel. A visszaadott lépést a game-service ellenőrzi és alkalmazza.

A választott technológia a Python 3.14, a FastAPI [[16]](#ref-16) keretrendszer és a python-chess [[17]](#ref-17) könyvtár. A python-chess ellenőrzi a kapott állást, és a Stockfish [[18]](#ref-18) sakkmotort a szabványos UCI protokollon keresztül, mélységi és időkorláttal futtatja, így magához a motorhoz nem kellett saját kódot írni. A Stockfish a legerősebb nyílt forráskódú sakkmotor. A FastAPI a kérést és a választ Pydantic modellek alapján validálja, az alkalmazást pedig az Uvicorn futtatja. A gépi ellenfél egyetlen rögzített erősséggel játszik, a keresési mélység alapértelmezése 10, a számítás pedig legfeljebb 8,5 másodperc. Nehézségi fokozatok nincsenek.

A belső felépítését egy lépéskérés útján az alábbi ábra mutatja. A Stockfish a szolgáltatással azonos konténerben, külön folyamatként fut. Egy példányban egy Stockfish-folyamat dolgozik, amely a kéréseket egymás után szolgálja ki.

```mermaid
%%{init: {'theme': 'default'}}%%
flowchart LR
    game["game-service"] -->|"POST /moves: FEN, variant"| api["FastAPI<br/>Pydantic-validáció"]
    api --> position["FEN és állás ellenőrzése<br/>python-chess"]
    position -->|"UCI"| stockfish["Stockfish<br/>UCI-folyamat"]
    stockfish -->|"UCI-lépés"| api
    api -->|"JSON: move"| game
```

*Az engine-service lépéskérése*

A konténerkép a hivatalos Python 3.14 slim képre épül, és a szolgáltatás nem root felhasználóként fut. Megjelenése a kódban az engine-service repó `engine_service` mappája.

#### 2.2.6 PostgreSQL (relációs adatbázis)

Célja a rendszer hosszú távon megőrzendő adatainak tárolása. Ezek a felhasználói fiókok a jelszavak hashével, a munkamenetek a refresh tokenek hashével és a befejezett játszmák a lépéstörténetükkel.

Az adatbázis egyetlen használója a platform-service. Minden SQL-t használó szolgáltatás saját adatbázist és saját adatbázis-felhasználót kap, és csak a sajátjához fér hozzá, ez a database per service minta [[19]](#ref-19). Jelenleg egy ilyen adatbázis van, a platform nevű, amelynek tulajdonosa az azonos nevű felhasználó. Szolgáltatások közötti SQL-lekérdezés nincs, egy ilyen igényt API-n vagy eseményen keresztül kell kiszolgálni.

A választott technológia a PostgreSQL 18 a hivatalos Alpine-alapú konténerképből, egyetlen példányban. Ingyenes és nyílt forráskódú, a hivatalos képe amd64 és arm64 architektúrán is fut, és kevés erőforrást igényel, ami a helyi futtatásnál számít, hiszen mellette a rendszer összes többi konténere is fut. Az EF Core támogatása kiforrott, az Npgsql szolgáltató [[20]](#ref-20) kiadásai követik az EF Core főverzióit, és az ASP.NET Core Identity is működik vele. A 18-as a döntés idején a legújabb stabil főverzió volt, és 2030 novemberéig kap javításokat [[21]](#ref-21). Széles körben használt, a Stack Overflow 2025-ös felmérésében 55,6%-kal a leggyakrabban használt adatbázis [[22]](#ref-22), így sok hozzá a dokumentáció és a példa. A replikáció és a particionálás a későbbi skálázást is lehetővé teszi.

Az elvetett alternatívák közül a Microsoft SQL Servernek saját EF Core szolgáltatója van, de nem nyílt forráskódú, az ingyenes Express kiadása erősen korlátozott, és a konténere csak x86-64 architektúrán támogatott. A MySQL és a MariaDB legelterjedtebb EF Core szolgáltatója a döntés idején még csak az EF Core 9-et támogatta. A MongoDB egy befejezett játszmát dokumentumként is jól tárolna, de az ASP.NET Core Identity relációs modellt használ, és a szerver licence az OSI szerint nem nyílt forráskódú.

A konfigurációja a következő.

- Egy üres adatkönyvtár első indításakor a `postgres/init/create-platform-database.sql` szkript létrehozza a platform-service adatbázisát és felhasználóját, majd megvonja a többi felhasználótól a kapcsolódás jogát. A szuperfelhasználó és a platform-service jelszava a `POSTGRES_ADMIN_PASSWORD` és a `POSTGRES_PLATFORM_PASSWORD` környezeti változóból jön.
- A migrációkat a platform-service képében lévő migrációs csomag futtatja egy egyszer lefutó konténerben, mielőtt a szolgáltatás elindul. A Microsoft is azt javasolja, hogy az EF Core migrációi a telepítés egy lépéseként fussanak, ne minden példány indulásakor [[23]](#ref-23). Így több példány esetén is egyszer futnak le, és maga a szolgáltatás akkor is elindul, ha az adatbázis éppen nem érhető el.

#### 2.2.7 Redis (a futó játszmák tárolója)

Célja a folyamatban lévő játszmák gyorsan és atomi műveletekkel elérhető tárolása. Itt vannak a futó játszmák, a felhasználók állapota, a párosítási sor, az órák határideje és a még el nem küldött események. Egyetlen használója a game-service.

A választott technológia a Redis 8.8 a hivatalos Alpine-alapú konténerképből, egyetlen példányban. A memóriában tárol, így egy lépés mentése ezredmásodpercek alatt lezajlik, a Lua-szkriptjei több kulcsot is atomi módon módosítanak, a Sorted Set típusa pedig hatékonyan megadja a lejárt határidőket.

Az elvetett alternatívák közül a game-service memóriájában tartott állapot kizárná a több példányt, és egy újraindulás minden futó játszmát elvesztene. A PostgreSQL-t a minden lépésnél szükséges írások és sorzárolások feleslegesen terhelnék.

A konfigurációja a következő.

- Az AOF-perzisztencia be van kapcsolva, így a Redis minden módosítást egy naplófájlba is kiír.
- A jelszó nélküli `default` felhasználó le van tiltva. A game-service saját felhasználója minden kulcsot elér, de az adminisztratív és a veszélyes parancsokat nem futtathatja.

A beállításai az infra repó `compose.yaml` fájljában vannak.

#### 2.2.8 RabbitMQ (üzenetközvetítő)

Célja, hogy a befejezett játszmák eseményeit megbízhatóan eljuttassa a game-service-től a platform-service-hez. A game-service a `game.events` tartós topic exchange-re küldi az eseményeket `game.finished` routing key-jel, ahonnan a platform-service saját, tartós `platform.game-finished` sorába kerülnek.

A választott technológia a RabbitMQ 4.4 a hivatalos, webes felügyeleti felülettel ellátott Alpine-alapú konténerképből, egyetlen példányban. Kiforrott üzenetközvetítő, a quorum queue típusú sorai tartósak, a kézbesítési korlátot, a késleltetett újrakézbesítést és a hibás üzenetek továbbítását beépítve kezelik, a felügyeleti felületén pedig a sorok és az üzenetek fejlesztés közben is megnézhetők.

Az elvetett alternatívák közül az Apache Kafka visszajátszható eseményfolyamokra készült, ami ehhez a feladathoz feleslegesen összetett és erőforrásigényes. A Redis Streamshez nem kellett volna új komponens, de akkor a platform-service a game-service saját Redis-tárolójához kapcsolódna, és az újrakézbesítést és a hibás üzenetek kezelését kézzel kellene megírni.

A konfigurációja a következő.

- A `platform.game-finished` sor házirendje 20 sikertelen kézbesítés után a `platform.game-finished.dlx` exchange-en keresztül a `platform.game-finished.dlq` sorba teszi az üzenetet. A visszaadott üzeneteket 5 másodperctől 60 másodpercig növekvő késleltetéssel kézbesíti újra.
- Minden szolgáltatás saját felhasználóval kapcsolódik. A game-service csak a `game.` kezdetű, a platform-service csak a `platform.` kezdetű erőforrásokat kezelheti, és a `game.events` exchange-et olvashatja.

A felhasználókat az infra repó `rabbitmq/rabbitmq.conf`, a házirendeket a `rabbitmq/definitions.json` fájlja adja meg, amelyet a RabbitMQ minden induláskor betölt.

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

A game-service szinkron HTTP-kéréssel kéri el a gépi lépést, mert a játszma a válasz nélkül nem folytatódhat. A befejezett játszmát viszont aszinkron üzenettel adja át, hogy az akkor is megmaradjon, ha a platform-service éppen nem fut. Egy szinkron hívásnál a platform-service kiesésekor a játszma nem kerülne mentésre, vagy a game-service-nek kellene újrapróbálkoznia.

A szolgáltatások egymást a Docker Compose szolgáltatásnevén érik el, így külön szolgáltatásfelderítésre nincs szükség. A platform-service-nek nincs belső végpontja, a játszmákat csak a RabbitMQ-n keresztül kapja meg, így nem kell olyan hívót hitelesítenie, amely nem a gatewayen keresztül érkezik.

<div style="break-after: page; page-break-after: always;"></div>

#### 2.3.1 Szerződések

A szolgáltatások három nyelven készülnek, és párhuzamosan fejlesztettük őket, ezért az interfészeiket design-first módon, gépileg olvasható szerződésekben írtuk le.

| Szerződés | Interfész | Szolgáltató | Fogyasztó |
|---|---|---|---|
| `platform-service.openapi.yaml` | REST API az `/api` alatt | platform-service | frontend |
| `game-service.asyncapi.yaml` | Socket.IO-események a `/ws/game` útvonalon | game-service | frontend |
| `engine-service.openapi.yaml` | a gépi lépés kérése | engine-service | game-service |
| `game-events.asyncapi.yaml` | események a RabbitMQ-n | game-service | platform-service |
| `shared-schemas.yaml` | a több szerződésben használt sémák | | |

A HTTP API-kat OpenAPI 3.1 [[24]](#ref-24), a Socket.IO-eseményeket és a RabbitMQ-üzeneteket AsyncAPI 3.1 [[25]](#ref-25) formátumban írtuk le. A sémák csak a JSON Schema azon kulcsszavait használják, amelyeket mindkét formátum ismer, így mindkettő hivatkozhat a közös sémafájlra. Az AsyncAPI-nak nincs Socket.IO-kötése, ezért a game-service szerződésében egy kliensesemény fogadó műveletként, egy szerveresemény küldő műveletként szerepel, egy esemény nyugtája pedig a művelet válasza. Minden szerződést a Redocly CLI [[26]](#ref-26) ellenőriz rögzített verzióval, `npx`-en keresztül, így a parancs minden fejlesztő gépén ugyanúgy fut.

Minden szerződés szemantikus verziót kap. Egy opcionális mező, esemény, végpont vagy felsorolásérték hozzáadása kompatibilis változás, mert az olvasó figyelmen kívül hagyja az ismeretlen mezőket, és hiba nélkül kezeli egy felsorolás ismeretlen értékét, ahogy a tolerant reader minta [[27]](#ref-27) javasolja. Minden kéréshez, válaszhoz és üzenethez tartozik példa a szerződésben. A szerződések közös adatkonvenciókat követnek, így ugyanaz a játszma ugyanúgy néz ki a Socket.IO-eseményekben, a RabbitMQ-üzenetben és a játszmaelőzmények API-jában. A mezők nevei camelCase formájúak, az időpontok RFC 3339 [[28]](#ref-28) szerinti UTC-időbélyegek, az időtartamok ezredmásodpercben értendők, az állást FEN-jelölés [[29]](#ref-29), a lépést pedig UCI-jelölés [[30]](#ref-30) írja le, például `e2e4`.

A szerződések egy helyen és verziózva, az infra repóban vannak, ezért a három nyelven írt szolgáltatás ugyanabból a forrásból dolgozik, és egy szerződés változását az érintett szolgáltatások gazdái is látják. A szerződéseket a szolgáltatók saját repójában is tarthattuk volna, de akkor minden fogyasztónak egy másik szolgáltatás repójában kellene keresnie őket.

#### 2.3.2 A platform-service REST API-ja

Célja, hogy a webes kliens elérje a fiókkezelést és a befejezett játszmákat. Egyetlen fogyasztója a frontend, ami a gatewayen keresztül, JSON-ban hívja.

| Végpont | Leírás |
|---|---|
| `POST /api/auth/register` | regisztráció felhasználónévvel, e-mail-címmel és jelszóval, utána a felhasználó be is van jelentkezve |
| `POST /api/auth/login` | bejelentkezés felhasználónévvel és jelszóval |
| `POST /api/auth/refresh` | a refresh token cseréje és új access token kiadása |
| `POST /api/auth/logout` | a munkamenet visszavonása és a cookie-k törlése |
| `GET /api/users/me` | a bejelentkezett felhasználó azonosítója és neve |
| `GET /api/games` | a felhasználó befejezett játszmái lapozva, a legújabbal kezdve |
| `GET /api/games/{gameId}` | egy befejezett játszma a lépéseivel |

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

Célja, hogy a kliens és a game-service valós időben, mindkét irányban küldhessen eseményeket egy élő játszma alatt. A szerver azonnal továbbítja az ellenfél lépését, a gépi lépést és a játszma végét, a kliensnek nem kell rendszeresen lekérdeznie az állapotot. A kliens a Socket.IO 4 [[31]](#ref-31) klienst használja az alapértelmezett névtérrel, a `/ws/game` útvonalon és csak WebSocket-átvitellel. Az access tokent a böngésző a kézfogáskor a cookie-ban küldi, és a gateway ellenőrzi.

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
| `gameStarted` | egy új játszma kezdetekor | a játszma teljes állapota |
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

A szerződés szerint a válasz 10 másodpercen belül megérkezik. Ugyanaz az állás bármikor újra lekérdezhető, így egy sikertelen kérés biztonságosan megismételhető.

A 400-as válasz hibás kérést vagy szabálytalan állást, a 422-es azt jelzi, hogy a soron következő félnek nincs szabályos lépése, vagy a játékváltozat nem támogatott. Ezekre ugyanaz a kérés ugyanazt a választ kapná. Az 500-as válasz a motor hibáját jelzi.

Az API-nak nincs hitelesítése, és nem olvassa az identitásfejléceket. Az engine-service egy belső Docker-hálózaton van, amelyen csak a game-service éri el, a gatewaynek pedig nincs felé útvonala.

#### 2.3.5 A befejezett játszma eseménye

Célja, hogy a game-service minden befejezett játszmát átadjon a platform-service-nek. A gépi ellenfél elleni és a megszakadt játszmák is eseményt kapnak.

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

<div style="break-after: page; page-break-after: always;"></div>

### 2.4 Fő folyamatok

Ez a fejezet a rendszer öt fő folyamatát mutatja be szekvenciadiagramokon. Az ábrák csak a komponensek közötti üzeneteket mutatják.

#### 2.4.1 Bejelentkezés és hitelesített kérés

```mermaid
%%{init: {'theme': 'default'}}%%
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

A regisztráció ugyanígy zajlik, csak előtte létrejön a fiók.

<div style="break-after: page; page-break-after: always;"></div>

#### 2.4.2 Párosítás és élő játszma két játékos között

```mermaid
%%{init: {'theme': 'default'}}%%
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

A game-service a sorban legrégebben váró felhasználót párosítja az új jelentkezővel, és véletlenszerűen sorsolja a színeket. A Redis-műveletek atomiak, így két egyszerre érkező esemény sem hoz létre két játszmát, és egy elavult lépést sem fogad el.

<div style="break-after: page; page-break-after: always;"></div>

#### 2.4.3 Játszma a gépi ellenfél ellen

```mermaid
%%{init: {'theme': 'default'}}%%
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
```

*Játszma a gépi ellenfél ellen*

A gépi lépést a game-service a felhasználó lépésének nyugtázása után, attól függetlenül kéri el, így a nyugta nem vár a motorra. Ha a gép világossal játszik, az első lépését rögtön a játszma kezdete után kéri. Ha a játszma közben véget ért, például feladással, a későn érkező gépi lépést eldobja.

<div style="break-after: page; page-break-after: always;"></div>

#### 2.4.4 A befejezett játszma átadása és mentése

```mermaid
%%{init: {'theme': 'default'}}%%
sequenceDiagram
    participant G as game-service
    participant R as Redis
    participant MQ as RabbitMQ
    participant P as platform-service
    participant DB as PostgreSQL

    G->>R: a játszma lezárása és az esemény az outboxba, egy atomi lépésben
    G->>MQ: game.finished.v1, mandatory jelzővel
    MQ-->>G: publisher confirm
    G->>R: az esemény törlése az outboxból

    MQ->>P: kézbesítés a platform.game-finished sorból
    P->>DB: a játszma mentése, ha még nincs feldolgozva
    P->>MQ: nyugtázás a tranzakció után
```

*A befejezett játszma útja a game-service-től az adatbázisig*

A game-service a játszma lezárását és az esemény outboxba írását egyetlen atomi lépésben végzi, ez a transactional outbox minta [[32]](#ref-32), ezért egy lezárt játszma eseménye nem veszhet el. Az esemény csak a broker megerősítése után kerül ki az outboxból, a platform-service pedig csak a mentés után nyugtáz. Így a kézbesítés legalább egyszeri, és az ismételt kézbesítést a platform-service az esemény azonosítója alapján szűri ki.

#### 2.4.5 Játszmaelőzmények és visszajátszás

```mermaid
%%{init: {'theme': 'default'}}%%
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

### 2.5 Az élő játszma állapotai és szabályai

A game-service minden felhasználóról nyilvántartja, hogy szabad, a párosításra vár, vagy egy játszmában vesz részt. A már várakozó vagy játszó felhasználó nem állhat be újra a sorba, és nem indíthat játszmát a gépi ellenfél ellen. Az állapotokat és az átmeneteket az alábbi ábra mutatja.

```mermaid
%%{init: {'theme': 'default'}}%%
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
    Befejezett --> Szabad: gameEnded
```

*Egy felhasználó állapotai a párosítástól a játszma végéig*

A játszma a sakk szabályai szerint ér véget. Időtúllépéskor a soron lévő játékos veszít, kivéve, ha az ellenfelének csak királya, vagy királya és egyetlen futója vagy huszárja maradt, mert ekkor döntetlen az eredmény. A háromszori ismétlést és az ötvenlépéses szabályt a game-service automatikusan alkalmazza, a döntetlent a játékosoknak nem kell igényelniük.

A sakkóra lépésenként nem ad többletidőt, és a gépi ellenfélnek nincs órája. A világos órája a kezdéskor indul, kivéve, ha a világossal a gép játszik, mert ilyenkor a felhasználó órája az első gépi lépés után indul. Két ember között minden lépés után a másik játékos órája jár. A gép elleni játszmában a motor gondolkodása alatt a felhasználó órája áll, és a gépi lépés rögzítésekor indul újra. Az időt a game-service méri, és egy óra lejártakor akkor is lezárja a játszmát, ha nem érkezik új esemény a kliensektől.

### 2.6 Adat- és adatbázisterv

Ebben a fejezetben a rendszer által tárolt adatokat és azok adatbázisra történő leképzését ismertetjük. A hosszú távon megőrzendő adatok, vagyis a felhasználói fiókok, a munkamenetek és a befejezett játszmák a platform-service PostgreSQL-adatbázisában vannak. A folyamatban lévő játszmák állapota a game-service Redis-tárolójában van. A két tároló között nincs közvetlen kapcsolat, egy játszma a befejezésekor egy üzenettel kerül át a PostgreSQL-be.

#### 2.6.1 Az EF Core leképzései

A sémát a C#-osztályokból és az entitáskonfigurációkból az EF Core migrációi hozzák létre, az entitások pedig az alábbi leképzéseket használják.

- Egy **entitástípus** egy táblának felel meg, és minden példánya egy sor. Az elsődleges kulcs mindenhol UUID, amelyet nem az adatbázis, hanem az alkalmazás állít elő 7-es verziójú UUID-ként [[33]](#ref-33). Ez egy időbélyeggel kezdődik, így időrendben növekszik, az indexben jobb a lokalitása, mint egy véletlen UUID-nak, és már a beszúrás előtt ismert.
- Egy **egy-több kapcsolat** az N oldalon lévő idegen kulccsal valósul meg. A munkamenet és a refresh tokenjei között a munkamenet oldalán egy gyűjtemény is van. A felhasználó és a munkamenetei között viszont csak az azonosító, mert a Domain nem ismeri az Identity felhasználótípusát. Mindkét kapcsolat kaszkádoltan töröl.
- Egy **árnyéktulajdonság** szerepel az EF Core modelljében és az adatbázisban, de a C#-osztályban nem. Ilyen a refresh token `session_id` idegen kulcsa és a játszmát jelentő esemény `event_id` azonosítója, így ezek nem terhelik a Domain osztályait.
- Egy **komplex típus** [[34]](#ref-34) kulcs és identitás nélküli értékobjektum, amelyet az EF Core a tulajdonos táblájának oszlopaiba képez le. Ilyen a játszma két játékosa és az időkontrollja, így egy játszma egyetlen sor marad.
- Egy **primitív gyűjtemény** szövegek listáját egyetlen PostgreSQL-tömboszlopba képezi le. Így tárolódnak egy játszma lépései egy `text[]` oszlopban, a lépések sorrendjében.
- Egy **konkurenciatoken** olyan oszlop, amelynek a betöltött értékét az EF Core a módosítás feltételébe is beleírja. A refresh token `replaced_at` oszlopa ilyen.
- Az **elnevezési konvenció** minden táblát és oszlopot snake_case formában nevez el, például a `StartedAt` tulajdonságból `started_at` oszlop lesz.
- Az **időpontok** `timestamptz`, vagyis `timestamp with time zone` oszlopokba kerülnek, mindig UTC szerint.

Minden use case a végén egyetlen mentéssel véglegesíti a módosításait, így azok egy tranzakcióban kerülnek az adatbázisba, vagy egyáltalán nem. Egy regisztráció például a felhasználót, az első munkamenetét és annak refresh tokenjét egyszerre menti.

#### 2.6.2 Az adatbázis entitás-relációs diagramja

A teljes sémát az alábbi ábra mutatja. A PK az elsődleges kulcsot, az FK az idegen kulcsot, az UK az egyedi indexet jelöli.

```mermaid
%%{init: {'theme': 'default'}}%%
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

<div style="break-after: page; page-break-after: always;"></div>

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

A két utolsó indexet egy migráció SQL-paranccsal hozza létre, mert az EF Core 10 egy komplex típus tulajdonságára nem tud indexet tenni. A játszmalista a `white_user_id = @user OR black_user_id = @user` feltétellel kérdez, amelyet a PostgreSQL a két index bitmapjének egyesítésével válaszol meg [[35]](#ref-35). Egy felhasználónak kevés játszmája van ahhoz, hogy az `ended_at` szerinti rendezés a memóriában is gyors legyen.

#### 2.6.3 A program objektummodellje

Az adatmodell osztálydiagramját az alábbi ábra mutatja. A `PlatformUser` osztály az Infrastructure rétegben van, a többi a Domainben. A felhasználóra a munkamenet és a játékos is csak az azonosítójával hivatkozik.

```mermaid
%%{init: {'theme': 'default'}}%%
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

#### 2.6.4 Entitások

A következő részek az egyes entitásokat írják le.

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

- Az `Id` mező a felhasználó egyedi azonosítója, amelyet a platform-service a regisztrációkor oszt ki. Minden szolgáltatás ezzel hivatkozik a felhasználóra, ez kerül az access token `sub` claimjébe és a játszmák játékosaihoz is.
- A `UserName` mező a felhasználónév, amellyel a felhasználó bejelentkezik, és amely a játszmákban megjelenik. Az oszlop hossza az Identity alapértelmezése, a szűkebb szabályt a validátor ellenőrzi.
- A `NormalizedUserName` mező a felhasználónév nagybetűs alakja, amelyet az Identity állít elő. Az egyedi indexe miatt két felhasználónév a kis- és nagybetűktől függetlenül sem egyezhet, és a bejelentkezés is ezen keres.
- Az `Email` mező az e-mail-cím, amely regisztrációkor kötelező.
- A `NormalizedEmail` mező az e-mail-cím nagybetűs alakja. Az Identity alapértelmezés szerint nem egyedi indexet tesz rá, ezt az entitáskonfiguráció teszi egyedivé, így két egyidejű regisztráció sem kaphatja meg ugyanazt a címet.
- A `PasswordHash` mező a jelszó sózott PBKDF2-hashe az Identity formátumában. A hash a saját paramétereit is tárolja, így a paraméterek későbbi szigorítása után a régi hashek is ellenőrizhetők maradnak.
- A `SecurityStamp` és a `ConcurrencyStamp` mezőt az Identity kezeli. Az utóbbi az EF Core konkurenciatokenje a felhasználó módosításaihoz.
- Az `EmailConfirmed`, a `PhoneNumber`, a `PhoneNumberConfirmed`, a `TwoFactorEnabled`, a `LockoutEnd`, a `LockoutEnabled` és az `AccessFailedCount` mező az Identity része, a rendszer nem használja őket. Az e-mail-címet nem ellenőrizzük, telefonszám és kétlépcsős azonosítás nincs, a fiókok zárolása pedig ki van kapcsolva.

##### Munkamenet entitás

Célja egy regisztráció vagy bejelentkezés és az abból frissítésekkel származó refresh tokenek összefogása. Egy munkamenet egyetlen sor módosításával visszavonható, és a visszavont munkamenet egyik tokenje sem fogadható el többé.

**Leképzése a kódban** a `Session` osztály a Domain rétegben. Egy új munkamenetet a `Start` metódus hoz létre az első refresh tokenjével, a frissítés szabályait a `Refresh` metódus alkalmazza, a `Revoke` metódust pedig a kijelentkezés hívja.

**Leképzése az adatbázisban** a `sessions` tábla egy-egy sora.

A **tulajdonságait** az alábbi táblázat sorolja fel.

| C# mezőnév | C# típus | PostgreSQL típus |
|---|---|---|
| `Id` | `Guid` | `uuid`, elsődleges kulcs |
| `UserId` | `Guid` | `uuid`, idegen kulcs a `users` táblára |
| `StartedAt` | `DateTimeOffset` | `timestamptz` |
| `RevokedAt` | `DateTimeOffset?` | `timestamptz` |
| `RefreshTokens` | `RefreshToken` gyűjtemény | nincs oszlopa |

- Az `Id` mező a munkamenet egyedi azonosítója, amelyet a Domain állít elő.
- A `UserId` mező tárolja, hogy melyik felhasználóhoz tartozik a munkamenet.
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

- Az `Id` mező a token sorának egyedi azonosítója.
- A `SessionId` árnyéktulajdonság tárolja, hogy melyik munkamenethez tartozik a token.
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

- Az `Id` mező a játszma azonosítója, amelyet a game-service a játszma kezdetekor állít elő, így a platform-service-nek nem kell sajátot adnia.
- Az `EventId` árnyéktulajdonság annak az eseménynek az azonosítója, amely a játszmát jelentette. Az egyedi indexe és az elsődleges kulcs együtt biztosítja, hogy egy ismételten kézbesített esemény ne hozzon létre második játszmát, így nincs szükség külön táblára a feldolgozott üzeneteknek. A repository állítja be, így a Domain semmit sem tud az üzenetekről.
- A `Variant` mező a játékváltozat, amelynek értéke jelenleg csak `standard` lehet.
- A `Kind` mező a játékos fajtája, amely `user` vagy `bot` lehet. A `Player.Create` metódus csak a `user` fajtájú játékosnál tartja meg a felhasználói azonosítót, így a gépi ellenfél sosem tesz egy játszmát egy felhasználó előzményei közé.
- A `UserId` mező a felhasználó azonosítója, a gépi ellenfélnél üres.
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

#### 2.6.5 A futó játszmák adatmodellje (Redis)

A game-service a következő kulcsokat használja a Redisben.

| Kulcs | Típus | Tartalom |
|---|---|---|
| `user:status:<userId>` | String | A felhasználó állapota. Értéke `queue`, ha a sorban vár, vagy `game:<gameId>`, ha játszik. Szabad felhasználónál a kulcs nem létezik. |
| `queue:players` | List | A véletlen ellenfélre váró játékos JSON-ként, a felhasználó azonosítójával és nevével. Mivel a párosítás azonnali, a lista legfeljebb egy elemű. |
| `game:<gameId>` | String | A futó játszma teljes állapota JSON-ként. |
| `game:deadlines` | Sorted Set | A játszmák határideje. Egy elem `<gameId>:<color>` alakú, vagyis a játszmát és a soron következő színt adja meg, a pontszáma pedig a lejárat időpontja Unix-időbélyegként, ezredmásodpercben. |
| `outbox:events` | List | A befejezett játszmák még el nem küldött `game.finished.v1` eseményei a keletkezésük sorrendjében. |

A játszma állapota a szerződés `GameState` sémájának JSON-alakja, kiegészítve az utolsó lépés időpontjával. A mezőit az alábbi táblázat sorolja fel. A soron következő fél színét a rendszer nem tárolja külön mezőben, hanem a FEN-ből olvassa ki.

| Mező | TypeScript típus | Tartalom |
|---|---|---|
| `gameId` | `string` | a játszma UUID v7 azonosítója |
| `variant` | `'standard'` | a játékváltozat, jelenleg csak a hagyományos sakk |
| `white`, `black` | `Player` | a világos és a sötét játékos, egy felhasználó vagy a gépi ellenfél |
| `fen` | `string` | az aktuális állás FEN-jelöléssel |
| `moves` | `string[]` | az eddigi lépések UCI-jelöléssel |
| `clock` | `Clock` | a két játékos hátralévő ideje és az éppen járó óra színe |
| `timeControl` | `TimeControl` | a kezdeti idő ezredmásodpercben, alapértelmezetten 600 000 |
| `startedAt` | `string` | a játszma kezdete UTC-időbélyegként |
| `lastMoveTimestamp` | `number` | az utolsó szabályos lépés időpontja Unix-időbélyegként, ezredmásodpercben |

A határidők azért vannak egy Sorted Setben, és nem kulcsonkénti lejárati időkben, mert így a game-service egyetlen `ZRANGE game:deadlines -inf <most> BYSCORE` lekérdezéssel megtalálja az összes lejárt határidőt. Emberi játékosnál a határidő az utolsó lépés időpontja és a játékos hátralévő idejének összege. A gépi lépés határideje a kérésétől számított 35 másodperc, vagyis a két 15 másodperces motorkérés és a Redis-parancsok 5 másodperces időkorlátjának összege. Ha a gépi lépés ennyi idő alatt sem kerül tárolásra, például mert a kérő példány leállt, egy példány atomi módon későbbre teszi a határidőt, és újra elkéri a lépést.

A több kulcsot érintő műveletek atomi Lua-szkriptek, amelyeket a kliens `EVALSHA` paranccsal futtat.

- A párosítás szkriptje ellenőrzi, hogy a felhasználó szabad-e, és ha a sorban vár valaki, egy lépésben létrehozza a játszmát, beállítja mindkét játékos állapotát, és bejegyzi az első határidőt.
- A lépés szkriptje csak akkor menti az új állapotot és a következő határidőt, ha a tárolt lépésszám még az, amelyből a game-service a lépést kiszámította. Ütközéskor a game-service újraolvassa a játszmát, és összesen legfeljebb háromszor próbálkozik. Ez optimista konkurenciakezelés, a sakk szabályait pedig nem a szkript, hanem a game-service ellenőrzi.
- A lezárás szkriptje egy lépésben törli a játszmát és a határidejét, felszabadítja a játékosokat, és az outboxba írja a `game.finished.v1` eseményt.

### 2.7 GUI-terv

A felület hat oldalból áll, a feliratai angolok. Minden oldal fejlécében a logó áll, bejelentkezés után pedig a Lobby és a History menüpont, a felhasználó neve és a kijelentkezés gombja is. A bejelentkezés, a regisztráció és a lobby bal oldalán díszítésként egy véletlenszerűen választott ismert megnyitás látható, a lobbyban a nevével együtt.

#### 2.7.1 Navigáció és átirányítások

- Vendéget a bejelentkezett felhasználóknak szóló oldalak a bejelentkezésre irányítják át, bejelentkezett felhasználót a bejelentkezés és a regisztráció a lobbyba.
- Futó játszma esetén a lobby a játszma oldalára irányít át, futó játszma nélkül a játszma oldala a lobbyba.
- Ismeretlen útvonalon egy „Page not found” oldal jelenik meg.

```mermaid
%%{init: {'theme': 'default'}}%%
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

#### 2.7.2 Bejelentkezés és regisztráció

![A regisztráció oldala](images/gui/register.png)

*A regisztráció oldala*

![A bejelentkezés oldala](images/gui/signin.png)

*A bejelentkezés oldala*

A regisztrációs mezők alatt gépelés közben megjelennek a szabályok, és a felület jelzi, melyik teljesül. A szerver hibái, például egy foglalt felhasználónév, a mező alatt jelennek meg. A sikeres regisztráció be is jelentkeztet.

#### 2.7.3 Lobby

![A lobby](images/gui/lobby.png)

*A lobby*

A címkék a játszmák szabályait foglalják össze. A „Find an opponent” gomb a várósorba tesz, ahonnan a „Stop searching” gombbal lehet kilépni, a „Start the game” gomb a gépi ellenfél elleni játszmát indítja. A kártyák alatt a három legutóbbi játszma látható.

#### 2.7.4 Játszma

![Játszma a gépi ellenfél ellen](images/gui/gameai.png)

*Játszma a gépi ellenfél ellen*

![Élő játszma egy másik felhasználó ellen](images/gui/game.png)

*Élő játszma egy másik felhasználó ellen*

A tábla mindig a felhasználó színe felől látszik. Lépni kattintással vagy a bábu áthúzásával lehet. Gyalogátváltoztatáskor egy felugró ablakban kell kiválasztani a bábut. A jobb oldali kártyák a két játékost mutatják a színükkel és az órájukkal, a gépi ellenfélnél „No clock” felirattal. A „Resign” gombbal megerősítés után feladható a játszma. A játszma végén egy eredménykártya jelenik meg, ahonnan a visszajátszásra vagy a lobbyba lehet lépni. Megszakadt kapcsolatnál figyelmeztető sáv jelenik meg.

![A gyalogátváltoztatás ablaka](images/gui/promotion.png)

*A gyalogátváltoztatás ablaka*

<div style="break-after: page; page-break-after: always;"></div>

#### 2.7.5 Játszmaelőzmények

![A játszmaelőzmények](images/gui/history.png)

*A játszmaelőzmények listája*

A lista oldalanként 20 játszmát mutat időben visszamenőleg. Játszmánként látható az ellenfél, a játszma dátuma, eredménye és a játékos színe. Egy játszmára kattintva annak visszajátszása nyílik meg.

#### 2.7.6 Visszajátszás

![Egy játszma visszajátszása](images/gui/replay.png)

*Egy befejezett játszma visszajátszása*

A lépéslistában egy lépésre kattintva a tábla az azutáni állást mutatja. A lépések között a gombokkal és a nyíl billentyűkkel is lehet lépkedni.

#### 2.7.7 Témák

![A barna téma](images/gui/theme.png)

*A lobby a barna témával*

A jobb alsó sarokban lévő kapcsolóval a zöld és a barna téma között lehet váltani. A téma a felület mellett a sakktábla mezőinek színét is megváltoztatja, a választást pedig a böngésző megjegyzi.

### 2.8 Telepítési diagram

Ez a fejezet a rendszer fizikai nézetét mutatja be, vagyis azt, hogy az egyes komponensek hol futnak, és hálózati szinten mit érnek el. A szolgáltatások mindenhol konténerként futnak. A diagramok nyilai azt mutatják, melyik elem melyiket éri el.

#### 2.8.1 Helyi futtatás (Docker Compose)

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
%%{init: {'theme': 'default'}}%%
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

A konténerek csak azokhoz a Docker-hálózatokhoz csatlakoznak, amelyekre szükségük van [[36]](#ref-36). A szétválasztás a legkisebb jogosultság elvét követi. A peremen álló gateway és a frontend egyik adattárolót sem éri el, így egy hiba bennük nem teszi elérhetővé az adatokat. Egy adattárolót csak az azt használó szolgáltatások érnek el, így a szolgáltatásonkénti adatbázis elve hálózati szinten is érvényesül. Az engine-service egy belső hálózaton van, amelyből nincs kijárat a külvilág felé, és csak a game-service éri el. Az adattárolók hálózatai azért nem belsők, mert belső hálózatról a fejlesztői Compose fájl nem tudna portot megnyitni.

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
%%{init: {'theme': 'default'}}%%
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

Utoljára a gateway indul el, így már az első kérést is ki tudja szolgálni.

Minden konténernek van health checkje [[37]](#ref-37), amely a konténeren belül fut.

| Konténer | Az ellenőrzés |
|---|---|
| envoy | a bash egy TCP-kapcsolaton lekéri az adminisztrációs felület `/ready` végpontját, mert a képben nincs curl és wget |
| frontend | a `wget` lekéri a kezdőoldalt |
| platform-service | a kép saját health probe programja lekéri a `/health/ready` végpontot |
| game-service | a `wget` lekéri a `/health` végpontot |
| engine-service | egy Python-parancs lekéri a `/health` végpontot |
| postgres | a `pg_isready` a konténeren belül, így csak az inicializáló szkriptek után sikeres |
| redis | a `redis-cli` a game-service felhasználójával küld egy `PING` parancsot |
| rabbitmq | az `nc` ellenőrzi, hogy az AMQP port fogad-e kapcsolatot |

Indulás közben a Docker 2 másodpercenként ellenőriz, így a Compose azonnal észreveszi, ha egy konténer egészséges lett, utána pedig 30 másodpercenként. Egy ellenőrzés legfeljebb 5 másodpercig tarthat, és három egymás utáni sikertelen ellenőrzés után a konténer egészségtelennek számít.

A `.env` fájl `COMPOSE_FILE` változója adja meg, hogy a `docker compose` parancsok melyik Compose fájlokat töltsék be. Alapértelmezés szerint ez a `compose.yaml` és a fejlesztői `compose.dev.yaml`. A fejlesztői fájl a szolgáltatások képét a szomszédos mappákba klónozott repókból építi, és az adattárolók, a RabbitMQ webes felügyeleti felülete és az engine-service portját a 127.0.0.1 címen is megnyitja, amelyet csak a saját gép ér el.

#### 2.8.2 Éles környezet (Azure)

A rendszer éles környezete a Microsoft Azure Sweden Central régiójában, egyetlen virtuális gépen fut, és a https://chess7ed.swedencentral.cloudapp.azure.com címen érhető el. A kialakítás fő szempontja az volt, hogy a rendszer egyszerűen és olcsón fusson a 100 dolláros Azure for Students hallgatói keretből.

A gép egy burstable teljesítményű `Standard_B2als_v2` méretű Linux virtuális gép 2 AMD EPYC vCPU-val, 4 GiB memóriával és 4 GiB swap területtel, 30 GB SSD tárhellyel és Ubuntu 24.04 LTS operációs rendszerrel. A gépen a Docker Engine és a Docker Compose ugyanazt a `compose.yaml` fájlt futtatja, mint helyben, a GitHub Container Registryben kiadott 1.0.0-s képekkel. A hálózati biztonsági csoport csak a 443-as HTTPS-portot és az adminisztrációhoz a 22-es SSH-portot engedi be, a 443-as porton pedig az Envoy fogadja a forgalmat.

```mermaid
%%{init: {'theme': 'default'}}%%
flowchart LR
    client(["Böngésző"])
    admin(["Üzemeltető"])
    pip["<b>Nyilvános IP-cím</b><br/>chess7ed.swedencentral.cloudapp.azure.com"]
    nsg["<b>Hálózati biztonsági csoport</b><br/>bejövő 443 és 22"]
    ghcr["<b>GitHub Container Registry</b><br/>az 1.0.0-s képek"]

    subgraph vm["Standard_B2als_v2 virtuális gép, Ubuntu 24.04 LTS"]
        compose["<b>Docker Compose</b><br/>a helyi futtatással azonos<br/>konténerek, hálózatok és kötetek"]
    end

    client -->|"HTTPS, WSS"| pip
    admin -->|"SSH"| pip
    pip --> nsg
    nsg -->|"443, a gateway"| compose
    nsg -->|"22"| vm
    compose -.->|"a képek letöltése"| ghcr
```

*Az éles környezet az Azure Sweden Central régiójában, az rg-chess-platform erőforráscsoportban*

A menedzselt konténerplatformok, például az AKS vagy az Azure Container Apps díjai és a tartós kötetekhez szükséges külön tárolók gyorsan elfogyasztanák a keretet, egy B-sorozatú virtuális gépen viszont a `compose.yaml` módosítás nélkül, többletköltség nélkül fut. A képek a GitHub Container Registryben vannak, amely nyilvános csomagokra ingyenes, így az Azure Container Registry havi díja sem merül fel. Az adattárolók is a gépen futó konténerek a saját köteteikkel, mert a menedzselt Azure-adatbázisok havi 15–25 dolláros díja néhány hónap alatt elfogyasztaná a keretet. A gateway szerepét az Envoy tölti be, így nincs szükség a költséges Azure Application Gatewayre, és a frontend is az Envoy mögül, ugyanazon a címen fut, ezért külön statikus webhelyszolgáltatás sem kell.

### 2.9 Hitelesítés és biztonság

A hitelesítés célja, hogy csak bejelentkezett felhasználó érhesse el a védett API-kat és a saját élő játszmáját, miközben a böngészőben a tokenek JavaScriptből nem olvashatók. A tokeneket a platform-service állítja ki, az ellenőrzésüket, a kapcsolatok titkosítását, a CSRF elleni origin-ellenőrzést és a bejelentkezési kísérletek korlátozását pedig az API gateway végzi.

#### 2.9.1 Bejelentkezés és tokenek

Regisztrációkor vagy sikeres bejelentkezéskor a platform-service két tokent ad ki. Az access token egy ES256-tal aláírt, 15 percig érvényes JWT. A `sub` claimje a felhasználó azonosítója, a `preferred_username` claimje a felhasználóneve, az `iss` értéke `platform-service`, az `aud` értéke `chess-platform`, és `iat` és `exp` időbélyeget is tartalmaz.

A refresh token 32 kriptográfiailag véletlen bájtból képzett, átlátszatlan érték, amely hét napig érvényes, és amelynek a platform-service csak az SHA-256 hashét tárolja. Frissítéskor a szolgáltatás új refresh tokent ad ki, és érvényteleníti az előzőt. Az új token ismét hét napig érvényes, így egy használt munkamenet folyamatosan meghosszabbodik. A legfeljebb 10 másodperce lecserélt tokennel érkező párhuzamos vagy ismételt frissítést a szolgáltatás még elfogadja, hogy egy elveszett válasz vagy két böngészőfül egyidejű frissítése ne léptesse ki a felhasználót. Egy ennél régebben lecserélt token visszatérése lopásra utal, ezért a szolgáltatás ilyenkor a teljes munkamenetet visszavonja.

| Cookie | Tartalom | Biztonsági beállítások | Útvonal |
|---|---|---|---|
| `__Host-access-token` | 15 perces access token | `HttpOnly`, `Secure`, `SameSite=Strict`, `Path=/`, `Domain` nélkül | minden kérés, a WebSocket-kézfogás is |
| `__Secure-refresh-token` | 7 napos refresh token | `HttpOnly`, `Secure`, `SameSite=Strict` | csak `/api/auth` |

A `HttpOnly` miatt a kliensoldali JavaScript nem tudja kiolvasni a tokeneket, a böngésző pedig automatikusan küldi őket. A `Secure` csak HTTPS-en engedi a cookie-k küldését. Ha egy védett REST-kérés vagy egy WebSocket-kapcsolat access tokenje lejárt, a kliens egyszer frissít, majd megismétli a kérést vagy újranyitja a kapcsolatot. A frontend a Web Locks API-val a böngészőfülek között is sorosítja a frissítést. Sikertelen frissítés után a felhasználónak újra be kell jelentkeznie. A gateway egy WebSocket-kapcsolat tokenjét csak a kézfogáskor ellenőrzi, így egy már felépült kapcsolatot, például egy hosszú játszmáét, a token lejárata nem bont fel.

Kijelentkezéskor a platform-service visszavonja a munkamenetet, a válasz törli mindkét cookie-t, a frontend pedig a WebSocket-kapcsolatot is bezárja. A már kiadott access token nem vonható vissza azonnal, a gateway a lejáratáig, legfeljebb 15 percig elfogadhatja, ezt az időablakot a rövid élettartam korlátozza. Hibás felhasználónév és hibás jelszó esetén ugyanaz a 401-es hibaüzenet érkezik, így a válasz nem árulja el, melyik adat volt hibás.

#### 2.9.2 Jelszavak, jogosultságok és bemenetek

A fiókokat az ASP.NET Core Identity kezeli. A jelszót a beépített `PasswordHasher` V3 formátumában tárolja, vagyis PBKDF2-vel, HMAC-SHA512-vel, 128 bites véletlen sóval és 100 000 iterációval, így a jelszó soha nem kerül olvasható formában az adatbázisba.

A felhasználónév 3–20 angol betűből, számjegyből, aláhúzásból vagy kötőjelből állhat. Az e-mail-cím kötelező és legfeljebb 254 karakteres, de a rendszer nem ellenőrzi, mert nem küld e-mailt. A felhasználónév és az e-mail-cím egyedisége a kis- és nagybetűtől független. A jelszó 8–128 karakter lehet, összetételi szabályok nélkül.

A frontend az űrlapokon előre ellenőrzi a regisztráció és a bejelentkezés adatait, de ez csak a felhasználó segítése, a platform-service minden bemenetet újra ellenőriz. A felhasználóhoz kötött jogosultságokat, például hogy egy játszma a felhasználóé-e, mindig az a szolgáltatás ellenőrzi, amelyik az adatot kezeli. Az ASP.NET Core Identity és az EF Core paraméterezett SQL-lekérdezésekkel éri el az adatbázist, ezért a felhasználói bemenet nem kerülhet SQL-kódként végrehajtásra.

<div style="break-after: page; page-break-after: always;"></div>

### 2.10 Hibakezelés és hibatűrés

A fejezet azt írja le, hogyan kezeli a rendszer a kapcsolatok, a szolgáltatások és az adattárolók kiesését, és hogyan jelzi a hibákat a kliensnek.

#### 2.10.1 Megszakadt kapcsolat és oldal-újratöltés

A frontend minden kapcsolódáskor, így egy megszakadt kapcsolat helyreállása és az oldal újratöltése után is a `getState` eseménnyel kéri le a szerver állapotát. Így a játszma ott folytatódik, ahol abbamaradt, a szerver ideje szerint számolt sakkórával. A kapcsolat megszakadása nem fejezi be a játszmát, és a játékos órája a szerveren tovább jár, így ha nem tér vissza, a játszma időtúllépéssel zárul. A párosításra váró felhasználó viszont kikerül a sorból, amikor az utolsó kapcsolata is megszűnik.

#### 2.10.2 A sakkmotor lassulása vagy hibája

A game-service legfeljebb 15 másodpercig vár az engine-service válaszára, és egy sikertelen kérést egyszer megismétel, kivéve a 400-as és a 422-es választ. Ha az ismételt kérés is sikertelen, a játszma `aborted` eredménnyel és `engineFailure` okkal zárul, és ugyanúgy bekerül az előzmények közé, mint bármely más játszma, így egy hibás vagy túlterhelt motor miatt sem ragad be. Az engine-service egy foglalt motorra legfeljebb egy másodpercig vár, utána hibával válaszol, a leállt Stockfish-folyamatot pedig újraindítja, és megismétli a számítást.

#### 2.10.3 A befejezett játszma átadásának hibái

Mivel az esemény előbb az outboxba kerül, a játszma a játékosok számára akkor is azonnal lezárul, ha a RabbitMQ vagy a platform-service éppen nem érhető el. Az `OutboxPublisher` 1,5 másodpercenként megpróbálja elküldeni az outbox legrégebbi eseményét, és a `mandatory` jelző miatt egy olyan esemény is az outboxban marad, amelyhez még nincs kötött sor. Amíg a platform-service nem fut, az események a tartós sorban várnak.

A platform-service egyszerre egy üzenetet dolgoz fel. Egy érvénytelen üzenetet azonnal a hibás üzenetek sorába tesz. Egy átmeneti adatbázishiba miatt visszaadott üzenetet a broker 5 másodperc múlva kézbesíti újra, és ez nem számít bele a kézbesítési korlátba, így egy adatbázis-kiesés egyetlen játszmát sem juttat a hibás üzenetek közé. Minden más hiba beleszámít a korlátba, és a késleltetés 60 másodpercig nő, így egy tartósan hibás üzenet körülbelül negyedóra után kerül a hibás üzenetek sorába. Ha a brokerrel a kapcsolat megszakad, vagy induláskor nem érhető el, a platform-service rendszeresen újra kapcsolódik, és közben az API tovább működik.

#### 2.10.4 A game-service vagy a Redis újraindulása

A game-service a memóriájában nem tárol játszmaállapotot, így újraindulás után azonnal folytatja a játszmákat, a kliensek pedig újra kapcsolódnak. A Redis a saját újraindulása után az AOF-naplóból állítja vissza a futó játszmákat, a határidőket és az outbox eseményeit. Az alapértelmezett, másodpercenkénti lemezre írás miatt ilyenkor legfeljebb az utolsó másodperc módosításai veszhetnek el.

#### 2.10.5 Elutasított események a kliensen

A game-service egy esemény elutasításakor a nyugtában a szerződésben rögzített hibakódot adja vissza, egy hibás tartalmú eseményre például `invalidPayload`, egy váratlan hibára `internalError` kódot. Ha a kód azt jelzi, hogy a kliens nézete elavult, például mert a felhasználó egy másik böngészőfülön már lépett vagy beállt a sorba, a frontend a `getState` eseménnyel átveszi a szerver állapotát. Minden más esetben hibaüzenetet jelenít meg.

### 2.11 Skálázhatóság

A fejezet azt írja le, hogyan növelhető a rendszer kapacitása, és mekkora terhelést bír a jelenlegi telepítés.

#### 2.11.1 A szolgáltatások horizontális skálázhatósága

A platform-service és az engine-service állapotmentes, így több példányban is futhatnak. A gateway a Docker szolgáltatásnevét a szolgáltatás minden példányának címére feloldja, és a példányok között elosztja a kéréseket, a platform-service adatbázis-kapcsolatait pedig kapcsolatkészlet kezeli. Az engine-service több példánya egy terheléselosztó mögött futhat.

A game-service bármelyik példánya kiszolgálhat bármelyik játszmát, mert a játszmák a Redisben vannak, a határidők ellenőrzését és az outbox továbbítását pedig bármelyik példány ütközés nélkül elvégezheti. Egy példány azonban az eseményeket csak a hozzá csatlakozott klienseknek tudja elküldeni, ezért több példányhoz a Socket.IO Redis-adapterét is be kellene kötni, amely a példányok között továbbítja az eseményeket. Ez jelenleg nincs megvalósítva, így a game-service egy példányban fut.

#### 2.11.2 Szűk keresztmetszetek és kezelésük

A legnagyobb erőforrásigényű komponens a sakkmotor. Egy engine-service-példány egyszerre csak egy lépést számol, így legfeljebb egy processzormagot foglal le, sok egyidejű gépi játszmához tehát több példány kell. A Redis memóriában dolgozik, és egy ilyen rendszer terhelésénél nagyságrendekkel több műveletet is kiszolgál. A PostgreSQL-t a játékmenet nem terheli, mert játszmánként csak egyetlen mentés történik, a játszma végén.

#### 2.11.3 Kapacitástervezés a követelményspecifikációhoz

A követelményspecifikáció legalább 1 000 regisztrált felhasználó és 100 egyidejű aktív játszma kiszolgálását írja elő. Becslésünk szerint 100 aktív játszma állapota, játszmánként 2–3 KB-tal, 1 MB-nál kevesebb memóriát foglal a Redisben. A 100 játszma másodpercenként átlagosan 30–50 lépést és körülbelül 100–150 kis WebSocket-keretet jelent, ami elhanyagolható sávszélesség. Az 1 000 felhasználó és a játszmáik a PostgreSQL számára kis adatmennyiség, a játszmalista pedig az indexek miatt gyors marad. Két ember közötti játszmáknál ehhez az éles környezet egyetlen virtuális gépe is bőven elegendő, sok egyidejű gépi játszmához viszont több motorpéldány kellene. Terheléses mérést nem végeztünk, ezért ezek becslések.

#### 2.11.4 Skálázás az éles felhőkörnyezetben

Ha a terhelés kinőné az egyetlen virtuális gépet, a szolgáltatások egy Kubernetes-klaszterre, például az AKS-re költözhetnének, ahol az engine-service példányainak számát a processzorterhelés alapján a Horizontal Pod Autoscaler állítaná. Az adattárolók menedzselt Azure-szolgáltatásokra cserélhetők, például az Azure Database for PostgreSQL Flexible Serverre és az Azure Managed Redisre, így a skálázásuk és a mentésük az Azure feladata lenne. A platform-service-nek csak egy kapcsolati karakterlánc kell, így a PostgreSQL cseréje kódváltozás nélkül működne, de az inicializáló szkript helyett a telepítésnek kellene létrehoznia az adatbázist és a felhasználót.

<div style="break-after: page; page-break-after: always;"></div>

### 2.12 A nem funkcionális követelmények teljesítése

Az alábbi táblázat a követelményspecifikáció nem funkcionális követelményeit és a teljesítésük módját foglalja össze.

| Követelmény | Teljesítés |
|---|---|
| Biztonság | A jelszavakat az ASP.NET Core Identity sózott PBKDF2-hashként tárolja, a bemeneteket a frontend és a platform-service is ellenőrzi, az adatbázist csak paraméterezett lekérdezések érik el, és a gateway kívülről csak HTTPS- és WSS-kapcsolatot fogad. |
| Használhatóság | A felület hat egyszerű oldalból áll, a tábla kiemeli a kiválasztott bábu szabályos lépéseit, és lépni kattintással és áthúzással is lehet. |
| Megbízhatóság | Minden befejezett játszma az outboxon és a tartós soron keresztül legalább egyszer eljut az adatbázisba, a rendszer pedig egyetlen játszmát sem töröl, így felhasználónként az utolsó 100-nál többet is megőriz. |
| Válaszidő | A platform-service aszinkron controllerekkel és lapozott, indexelt lekérdezésekkel dolgozik, egy oldal legfeljebb 100 játszmát tartalmaz, a gateway pedig közvetlenül továbbítja a kéréseket. |
| Valós idejű késleltetés | Egy lépés egyetlen WebSocket-üzenet, amelyet a game-service a Redisbe írás után azonnal elküld az ellenfél minden kapcsolatára, a kliensnek nem kell lekérdeznie az állapotot. |
| Skálázhatóság | A futó játszmák a Redisben vannak, a szolgáltatások egymástól függetlenül skálázhatók, és a becslés szerint 100 aktív játszmát egyetlen virtuális gép is kiszolgál. |
| Platformfüggőség | A webes kliens csak szabványos webes technológiákat használ, böngészőspecifikus kód nélkül. |
| Bővíthetőség | A szerződések minden játszmánál tartalmazzák a játékváltozatot és az időkontrollt, így egy új játékmód, például a Chess960, kompatibilis szerződésbővítéssel vezethető be, és csak a szabálykönyvtárnak és a motornak kell támogatnia. |
| Hordozhatóság | Minden kiszolgáló komponens Docker-konténerben fut, a beállításait környezeti változókból kapja, és ugyanaz a Compose fájl fut a fejlesztői gépen és az éles virtuális gépen. |

### 2.13 Tesztelés

A szolgáltatások automatizált tesztjei a saját repóikban vannak. A külső infrastruktúrát nem igénylő, gyors unit- és komponenstesztek a belső logikát vizsgálják, az integrációs tesztek pedig ott használnak valódi adatbázist, Redist vagy üzenetközvetítőt, ahol ezek viselkedése a szolgáltatás működésének része. A CI minden szolgáltatásnál lefuttatja a tesztjeit és a buildet. A tesztek a frontendben és a game-service-ben az `npm test`, az engine-service-ben a `python -m pytest tests -q`, a platform-service-ben a `dotnet test` paranccsal futnak.

#### 2.13.1 Webes kliens (frontend)

A unit- és komponenstesztek a Vitesttel, a React Testing Libraryvel és a jsdommal ellenőrzik a kliensoldali logikát és a felület komponenseit, többek között a játékszabályok és az óra kezelését, a játszma és a kapcsolat állapotát, a lobby műveleteit, az űrlapok szabályait, az útvonalak védelmét, valamint a játszma, az előzmények és a visszajátszás oldalát. A böngészőben elérhető, de a jsdomból hiányzó funkciókat a tesztkörnyezet helyettesíti.

A valódi HTTP-kliens, a Socket.IO-kliens és a hibakezelés külön teszteket kap. A szolgáltatások hamis megvalósításai, vagyis a fake Auth API, Games API és game socket a szerződések példáihoz igazodnak, és saját tesztjeik is vannak. A `dev:fake` mód ezekkel a böngészőben is elindítja a felületet a szolgáltatások nélkül. Végponttól végpontig tartó, valódi böngészőben futó tesztek még nincsenek.

#### 2.13.2 platform-service

A unit-tesztek az xUnit v3-mal a Domain és az Application réteg üzleti logikáját vizsgálják, például a regisztrációt, a bejelentkezést, a munkameneteket és a tokeneket, a játszmaelőzmények feldolgozását és a validátorokat. Kézzel írt fake repositoryk és szolgáltatások, valamint egy szabályozható tesztóra miatt Docker nélkül futnak.

Az integrációs tesztek a teljes ASP.NET Core alkalmazást a memóriában indítják el a `WebApplicationFactory` segítségével. Ellenőrzik a HTTP-végpontokat, a hitelesítést és a cookie-kat, a JSON-konvenciókat, a hibák ProblemDetails-válasszá alakítását, az API leírását, az adatbázis-műveleteket és a RabbitMQ-fogyasztót. A PostgreSQL-t és a RabbitMQ-t a Testcontainers valódi konténerben indítja, az adatbázison a migrációk is lefutnak, a RabbitMQ-tesztek pedig saját virtuális hosttal és jogosultságokkal dolgoznak. Ezek futtatásához Docker kell.

A végpontok kézzel a fejlesztői Scalar API-felületen is kipróbálhatók sikeres és hibás kérésekkel, lejárt tokennel és lejárt munkamenettel.

#### 2.13.3 game-service

A unit-tesztek a Vitesttel ellenőrzik a sakkszabályokat, az órát, a beállításokat, a motor kliensét, az outbox küldési logikáját, a játszma és a Socket.IO-gateway műveleteit, valamint a hibás események nyugtázását. A külső komponensek egy részét a tesztek helyettesítik, így az üzleti szabályok gyorsan vizsgálhatók.

A `RedisService` tesztjei nem helyettesített klienssel, hanem a Testcontainers által indított valódi Redisben futnak. Így az atomi Lua-szkriptek, a több kulcsot érintő állapotváltozások, a párosítás, az órák határideje és az outbox tárolása is ellenőrizhető. Ezekhez Docker kell.

#### 2.13.4 engine-service

A unit- és API-tesztek a pytesttel vizsgálják a health végpontot, a kapott FEN és a játékváltozat ellenőrzését, a végállások és a hibás kérések kezelését, valamint a válasz szerkezetét. A motorfolyamat újraindítását egy helyettesített folyamattal tesztelik, így a hibakezelés és a korlátok külön is ellenőrizhetők.

A `test_engine_real.py` valódi Stockfish-folyamatot indít, és ellenőrzi, hogy a kezdőállásra adott lépés szabályos. Ez a teszt csak akkor fut, ha a Stockfish elérhető, és a `STOCKFISH_PATH` be van állítva, a CI pedig telepíti is a motort. A CI ezen felül felépíti és elindítja a konténerképet, megvárja az egészséges állapotot, majd egy HTTP-kéréssel ellenőrzi, hogy a végpont szabályos lépést ad vissza.

Kézzel különféle érvényes és érvénytelen állásokkal próbálható ki a végpont, valamint a motor hibás vagy elérhetetlen állapotának kezelése.

#### 2.13.5 Teljes rendszer és kézi tesztelés

Az infra repó `scripts/smoke-test.mjs` szkriptje a Docker Compose-zal elindított teljes rendszert a gatewayen keresztül vizsgálja. Ellenőrzi többek között, hogy betölt-e a webes kliens, működnek-e a tokenhez kötött útvonalak és a platform-service API-ja, megfelelő-e a WebSocket-útvonal hozzáférése, érvényesül-e a rate limit, és megjelenik-e a felhasználó előzményei között a RabbitMQ-ra küldött befejezett játszma. Ez a teszt a rendszer összeállítását ellenőrzi, és nem helyettesíti a szolgáltatások saját tesztjeit.

A teljes rendszer kézi átvételéhez legalább az alábbi forgatókönyveket javasoljuk.

- Regisztráció, bejelentkezés, a munkamenet megmaradása oldalfrissítés után, majd kijelentkezés.
- Két felhasználó párosítása két külön böngészőben vagy privát ablakban, lépések küldése és megjelenésük a másik kliensen.
- Játszma a gépi ellenfél ellen, azt az esetet is beleértve, amikor a gép kezd.
- Matt, patt, döntetlen, feladás és időtúllépés, és a végeredmény megjelenése mindkét kliensen és az előzmények között.
- A böngésző kapcsolatának megszakítása és visszaállítása, egy futó játszma folytatása és a várakozó felhasználó kikerülése a sorból.
- Egy szolgáltatás vagy adattároló kiesése, a felhasználónak adott visszajelzés, a naplók és a helyreállás.
- A felület Chrome-ban, Firefoxban és Edge-ben, különböző ablakméretekkel és üres vagy hibás állapotokkal.

A kézi tesztek eredményét, a tesztelt verziót és a talált hibákat a kiadás előtti ellenőrzőlistában érdemes rögzíteni.

<div style="page-break-after: always;"></div>

## 3. Telepítési leírás

A rendszer helyben Docker Compose-zal fut. A rendszerkövetelmények a következők.

- Windowson és macOS-en Docker Desktop, Linuxon Docker Engine, legalább 5.7.0-s Docker Compose-zal.
- Node.js 22.19 vagy újabb a szkriptekhez, valamint Git.
- Szabad 8443-as port a gatewaynek, és a fejlesztői beállítások miatt szabad 5432-es, 5672-es, 6379-es, 8000-es és 15672-es port.
- A konténerek nyugalmi állapotban együtt kb. 650 MB memóriát használnak. A Docker Desktop Windowson 8 GB [[38]](#ref-38), macOS-en legalább 4 GB memóriát ír elő [[39]](#ref-39).
- Kb. 2,3 GB szabad lemezterület a képeknek.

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

Ezután a rendszer a https://localhost:8443 címen érhető el. Két felhasználó közötti játszmához a második felhasználónak egy másik böngészőben vagy egy privát ablakban kell bejelentkeznie, mert egy böngésző fülei ugyanazokat a cookie-kat használják.

Egy szolgáltatás kiadott verziójának futtatásához az `.env` fájlban a szolgáltatás képcímkéjét a verziószámra kell állítani, ekkor a Compose a képet a GitHub Container Registryből tölti le.

Leállítás az adatok megtartásával:

```bash
docker compose down
```

Leállítás az adatok törlésével:

```bash
docker compose down --volumes
```

<div style="page-break-after: always;"></div>

## 4. A program készítése során felhasznált eszközök

| Eszköz | Felhasználás |
|---|---|
| TypeScript | a frontend és a game-service nyelve |
| chess.js | a sakk szabályai a kliensen és a game-service-ben |
| React, React DOM, React Router és Vite | a kliens felülete, útvonalai és buildelése |
| Chakra UI és Emotion | a felület komponensei és a színtémák |
| TanStack Query és Zustand | a szerveradatok és az élő játszma állapota a kliensen |
| react-chessboard | a sakktábla megjelenítése |
| Socket.IO és Socket.IO Client | a valós idejű kapcsolat a kliens és a game-service között |
| Node.js, NestJS, NestJS Config, Express-adapter, RxJS és reflect-metadata | a game-service futtatása, felépítése és konfigurálása |
| node-redis és Lua | a futó játszmák kezelése a Redisben és az atomi szkriptek |
| amqplib | a befejezett játszmák küldése a RabbitMQ-ba |
| .NET 10, ASP.NET Core és ASP.NET Core Identity | a platform-service HTTP API-ja és a fiókkezelés |
| Entity Framework Core és Npgsql | az adatbázis elérése és a migrációk |
| FluentValidation | a kérések validálása |
| Microsoft.IdentityModel.JsonWebTokens | az access tokenek aláírása |
| RabbitMQ.Client | a befejezett játszmák fogadása |
| Scalar | a kipróbálható API-leírás fejlesztői módban |
| Python, FastAPI, Uvicorn, Pydantic és python-chess | az engine-service HTTP API-ja és az állások kezelése |
| Stockfish | a gépi ellenfél lépéseinek kiszámítása |
| PostgreSQL, Redis és RabbitMQ | a tartós adatok, a futó játszmák és az üzenetközvetítés |
| Envoy és nginx | az API gateway és a frontend statikus fájljainak kiszolgálása |
| Docker, Docker Compose és Docker Buildx | a konténerek, a helyi rendszer futtatása és a több processzor-architektúrára készülő képek |
| OpenSSL | a helyi fejlesztői tanúsítványok előállítása |
| OpenAPI, AsyncAPI és Redocly CLI | a szolgáltatások közötti szerződések leírása és ellenőrzése |
| Vitest, React Testing Library, Testing Library DOM, jest-dom, user-event és jsdom | a frontend és a game-service tesztjei |
| pytest és HTTPX | az engine-service tesztjei |
| xUnit v3 és Microsoft Testing Platform | a platform-service tesztjei |
| Testcontainers | a tesztekhez szükséges Redis, PostgreSQL és RabbitMQ konténerben |
| ESLint, Prettier, .NET SDK, EF Core CLI, pip és npm | a statikus kódellenőrzés, a formázás, a fordítás, a migrációk és a függőségek kezelése |
| GitHub Actions és GitHub Container Registry | a CI-folyamatok, valamint a konténerképek építése és közzététele |
| Git és GitHub | a verziókezelés, a pull requestek és a csapatmunka |
| Visual Studio és Visual Studio Code | a fejlesztés és a dokumentáció szerkesztése |
| Notepad és Notepad++ | a szöveges fájlok és konfigurációk gyors szerkesztése |
| Mermaid és Markdown | a dokumentáció és az ábrái |
| Microsoft Word és Adobe Acrobat | a dokumentumok szerkesztése és a PDF-ek kezelése |
| Google Chrome és Brave | a felület kipróbálása böngészőben |
| GitHub Copilot, Microsoft Copilot, Claude és Gemini | a fejlesztés és a dokumentáció támogatása, a kódot és a szöveget a fejlesztők ellenőrizték |
| Microsoft Azure | az éles környezet virtuális gépe és hálózata |

<div style="page-break-after: always;"></div>

## 5. Összefoglalás

A feladatkiírás minden alapfunkcióját megvalósítottuk, vagyis a felhasználók kezelését, az élő játszmát két játékos között a szabályok betartatásával, a korábbi játszmák visszajátszását és a gépi ellenfelet. Az extra funkciók közül a sáncolás, a gyalogátváltoztatás, a sakkóra és a sakktábla két színtémája készült el.

Mindannyiunknak ez volt az első projektje mikroszolgáltatás-architektúrával. A legnehezebb az eleje volt, amikor a nulláról kellett elindulni, és össze kellett gyűjteni a szükséges technológiákat, megtervezni az architektúrát. Miután ezeket eldöntöttük, a fejlesztés már jóval könnyebben haladt.

A mikroszolgáltatások miatt a feladatokat könnyű volt szétosztani, mert mindenki a saját, általa választott szolgáltatásán dolgozhatott. A szolgáltatások közötti szerződéseket még a fejlesztés előtt megírtuk, ami jelentősen megkönnyítette a párhuzamos munkát. Az alapos tervezés, annak dokumentációja és a szerződések elkészítése kifizetődőnek bizonyult, mert az alkalmazás már az első összeállításkor is gördülékenyen működött. Docker Compose-zal bárki egyetlen paranccsal elindíthatta a teljes rendszert.

Egy monolitikus alkalmazáshoz képest a mikroszolgáltatás-architektúra több fejlesztési erőfeszítést is igényelt, külön kellett gondoskodni az API gatewayről, az üzenetközvetítőről, a hitelesítésről és több adattárolóról. Egy ilyen rendszer tervezése és elkészítése, továbbá a valós idejű és elosztott működés implementálása is értékes tapasztalat volt.

A tervezéskor az is célunk volt, hogy a rendszer könnyen bővíthető legyen. Ez is teljesült, a jövőbeli fejlesztések nagy része egy új szolgáltatással vagy a szerződések kompatibilis bővítésével, a kész komponensek jelentős módosítása nélkül adható az alkalmazáshoz.

<div style="page-break-after: always;"></div>

## 6. Továbbfejlesztési lehetőségek

A rendszert több irányban is tovább lehet fejleszteni.

- A **játszmaelőzmények szűrése** ellenfélre, eredményre, játékmódra és időszakra. A `GET /api/games` ehhez új, opcionális paramétereket kapna.
- Az **élő közvetítés**, amelyben egy megosztható linken bárki nézhetné a játszmát.
- Az **Élő-pontszám** [[40]](#ref-40) és az ahhoz igazodó párosítás. A pontszámot egy új fogyasztó számolhatná a `game.finished.v1` eseményekből, a game-service módosítása nélkül.
- A **barátok és a kihívás**, vagyis keresés név alapján, barátlista a platform-service-ben és egy barát közvetlen kihívása a game-service új Socket.IO-eseményeivel.
- **Új játékmódok**, például a Chess960.
- Az **aszinkron játszmák**, amelyekben napok jutnak egy lépésre, és egy felhasználónak egyszerre több játszmája is lehet. A játszmák tartós adatbázisba kerülnének, a játékost pedig értesíteni lehetne a lépéséről.
- A **központi naplózás és monitorozás**. A szolgáltatások most a konténerek standard kimenetére naplóznak, a naplók egy helyre gyűjtése, a metrikák és a riasztások, például az Azure Monitorral, gyorsítanák a hibák felderítését.
- A **végponttól végpontig tartó tesztek** Playwrighttal, Chrome-ban, Firefoxban és Edge-ben.

<div style="page-break-after: always;"></div>

## 7. Hivatkozások

<a id="ref-1"></a>[1] A C4 modell honlapja\
<https://c4model.com/>

<a id="ref-2"></a>[2] The Twelve-Factor App, a build, a kiadás és a futtatás szétválasztása\
<https://www.12factor.net/build-release-run>

<a id="ref-3"></a>[3] Microsoft Azure Architecture Center, a gateway offloading minta\
<https://learn.microsoft.com/azure/architecture/patterns/gateway-offloading>

<a id="ref-4"></a>[4] Az Envoy jwt_authn szűrőjének dokumentációja\
<https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/jwt_authn_filter>

<a id="ref-5"></a>[5] Az Envoy local rate limit szűrőjének dokumentációja\
<https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/local_rate_limit_filter>

<a id="ref-6"></a>[6] A Supabase Auth rate limitjei\
<https://supabase.com/docs/guides/auth/rate-limits>

<a id="ref-7"></a>[7] A React honlapja\
<https://react.dev/>

<a id="ref-8"></a>[8] Az ASP.NET Core dokumentációja\
<https://learn.microsoft.com/aspnet/core/>

<a id="ref-9"></a>[9] Az ASP.NET Core Identity beállításai\
<https://learn.microsoft.com/aspnet/core/security/authentication/identity-configuration?view=aspnetcore-10.0>

<a id="ref-10"></a>[10] dotnet/dotnet-docker 4300-as issue, health check a shell nélküli képekben\
<https://github.com/dotnet/dotnet-docker/issues/4300>

<a id="ref-11"></a>[11] Robert C. Martin, The Clean Architecture\
<https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html>

<a id="ref-12"></a>[12] A FluentValidation dokumentációja\
<https://docs.fluentvalidation.net/>

<a id="ref-13"></a>[13] RFC 9457, Problem Details for HTTP APIs\
<https://www.rfc-editor.org/rfc/rfc9457>

<a id="ref-14"></a>[14] A NestJS dokumentációja, WebSocket gatewayek\
<https://docs.nestjs.com/websockets/gateways>

<a id="ref-15"></a>[15] A chess.js könyvtár\
<https://github.com/jhlywa/chess.js>

<a id="ref-16"></a>[16] A FastAPI dokumentációja\
<https://fastapi.tiangolo.com/>

<a id="ref-17"></a>[17] A python-chess könyvtár dokumentációja\
<https://python-chess.readthedocs.io/>

<a id="ref-18"></a>[18] A Stockfish sakkmotor honlapja\
<https://stockfishchess.org/>

<a id="ref-19"></a>[19] microservices.io, a database per service minta\
<https://microservices.io/patterns/data/database-per-service>

<a id="ref-20"></a>[20] Az Npgsql EF Core szolgáltató dokumentációja\
<https://www.npgsql.org/efcore/>

<a id="ref-21"></a>[21] A PostgreSQL verziózási szabályai\
<https://www.postgresql.org/support/versioning/>

<a id="ref-22"></a>[22] Stack Overflow Developer Survey 2025, technológiák\
<https://survey.stackoverflow.co/2025/technology>

<a id="ref-23"></a>[23] Az EF Core migrációinak alkalmazása\
<https://learn.microsoft.com/ef/core/managing-schemas/migrations/applying>

<a id="ref-24"></a>[24] OpenAPI Specification 3.1\
<https://spec.openapis.org/oas/v3.1.1.html>

<a id="ref-25"></a>[25] AsyncAPI Specification 3.1.0\
<https://www.asyncapi.com/docs/reference/specification/v3.1.0>

<a id="ref-26"></a>[26] A Redocly CLI\
<https://github.com/Redocly/redocly-cli>

<a id="ref-27"></a>[27] Martin Fowler, Tolerant Reader\
<https://martinfowler.com/bliki/TolerantReader.html>

<a id="ref-28"></a>[28] RFC 3339, Date and Time on the Internet\
<https://www.rfc-editor.org/rfc/rfc3339>

<a id="ref-29"></a>[29] Forsyth–Edwards-jelölés, Chess Programming Wiki\
<https://www.chessprogramming.org/Forsyth-Edwards_Notation>

<a id="ref-30"></a>[30] A UCI protokoll, Chess Programming Wiki\
<https://www.chessprogramming.org/UCI>

<a id="ref-31"></a>[31] A Socket.IO dokumentációja, események nyugtázással\
<https://socket.io/docs/v4/emitting-events/#acknowledgements>

<a id="ref-32"></a>[32] microservices.io, a transactional outbox minta\
<https://microservices.io/patterns/data/transactional-outbox>

<a id="ref-33"></a>[33] RFC 9562, Universally Unique IDentifiers\
<https://www.rfc-editor.org/rfc/rfc9562>

<a id="ref-34"></a>[34] Az EF Core 8 újdonságai, értékobjektumok komplex típusokkal\
<https://learn.microsoft.com/ef/core/what-is-new/ef-core-8.0/whatsnew#value-objects-using-complex-types>

<a id="ref-35"></a>[35] PostgreSQL 18, több index kombinálása\
<https://www.postgresql.org/docs/18/indexes-bitmap-scans.html>

<a id="ref-36"></a>[36] Hálózatok a Docker Compose-ban\
<https://docs.docker.com/compose/how-tos/networking/>

<a id="ref-37"></a>[37] A Compose fájl referenciája, a szolgáltatások beállításai\
<https://docs.docker.com/reference/compose-file/services/>

<a id="ref-38"></a>[38] A Docker Desktop telepítése Windowsra\
<https://docs.docker.com/desktop/setup/install/windows-install/>

<a id="ref-39"></a>[39] A Docker Desktop telepítése macOS-re\
<https://docs.docker.com/desktop/setup/install/mac-install/>

<a id="ref-40"></a>[40] Élő-pontrendszer, Wikipédia\
<https://hu.wikipedia.org/wiki/Élő-pontrendszer>
