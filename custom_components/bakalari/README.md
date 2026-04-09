# Bakalari pro Home Assistant

Custom integrace pro Bakaláře API v3.

## Co umí

- více dětí přes více config entries v Home Assistantu
- přehled dítěte a účtu
- poslední známku
- jeden senzor pro každý předmět
- aktuální úkoly s přehledem nejbližších termínů
- dnešní rozvrh a nejbližší hodinu
- kalendář rozvrhu a samostatné kalendáře pro jednotlivé předměty
- sidebar panel s klasickou mřížkou rozvrhu pro tento a příští týden, se sekcí známek, s detailním přehledem úkolů a se sekcí zpráv
- nepřečtené zprávy Komens
- poslední zprávu Komens
- kalendář školních akcí

## Jak přidat více dětí

Přidej integraci `Bakalari` opakovaně. Každý config entry představuje jedno dítě nebo jeden Bakaláři účet.

## Poznámky

- URL může být jak adresa login stránky, tak základní URL školy
- známky a zprávy jsou ukládány v atributech senzorů v omezeném počtu, aby se zbytečně nenafukoval stav Home Assistantu
- v panelu `Bakalari` je i záložka `Známky`, kde je přehled předmětů, průměrů a celý seznam jednotlivých známek
- `Actual homeworks` ukazuje počet otevřených úkolů a v atributech drží přehled nejbližších úkolů
- v panelu `Bakalari` je nově záložka `Úkoly`, kde je celý seznam úkolů a po kliknutí i plné zadání vybraného úkolu
- úkol lze označit jako hotový i nehotový přes service `bakalari.set_homework_done`, takže to jde použít i z automatizací nebo externího e-ink panelu
- v panelu `Bakalari` je i záložka `Zprávy`, kde je seznam Komens zpráv, detail vybrané zprávy a filtry pro přijaté, odeslané i nástěnku
- `Today's timetable` drží dnešní hodiny včetně změn a zrušených hodin
- `Next lesson` ukazuje právě probíhající nebo nejbližší následující hodinu, případně stav `No upcoming lesson`
- v levém menu HA je panel `Bakalari` s klasickým školním rozvrhem po dnech a hodinách, se seznamem úkolů a se sekcí zpráv
- `Unread messages` obsahuje jen stručný přehled posledních zpráv
- plný obsah poslední zprávy a přílohy najdeš v senzoru `Latest message`
- kalendář `Timetable` vystavuje celý rozvrh jako kalendářové události
- pro každý předmět vzniká i samostatný kalendář `Timetable - <Předmět>`
- kalendář `Events` vystavuje školní akce z Bakalářů do Home Assistant kalendáře
