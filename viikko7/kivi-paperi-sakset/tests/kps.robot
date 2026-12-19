*** Settings ***
Resource          resource.robot
Suite Setup       Start Server And Browser
Suite Teardown    Stop Server And Browser
Test Setup        Open Home Page
Test Teardown     Close Current Session


*** Test Cases ***
Home Page Displays All Three Game Modes
    Get Text    body    contains    Kivi–Paperi–Sakset
    Get Text    body    contains    Ihmistä vastaan
    Get Text    body    contains    Tekoälyä vastaan
    Get Text    body    contains    Parannettua tekoälyä vastaan

Player Vs Player Tracks Wins And Ties
    Start Game Mode    Ihmistä vastaan
    Score Should Be    0    0    0

    Play PvP Round    Kivi    Sakset
    Score Should Be    1    0    0
    Get Text    id=viimeisin-kierros    contains    Pelaaja 1 valitsi Kivi
    Get Text    id=viimeisin-kierros    contains    Pelaaja 2 valitsi Sakset

    Play PvP Round    Kivi    Paperi
    Score Should Be    1    0    1

    Play PvP Round    Sakset    Sakset
    Score Should Be    1    1    1

Player Vs Simple AI Plays Deterministic Sequence
    Start Game Mode    Tekoälyä vastaan
    Score Should Be    0    0    0

    # Simple AI cycles: Paperi -> Sakset -> Kivi
    Play Move    Sakset
    Score Should Be    1    0    0
    Get Text    id=viimeisin-kierros    contains    Tietokone valitsi Paperi

    Play Move    Kivi
    Score Should Be    2    0    0
    Get Text    id=viimeisin-kierros    contains    Tietokone valitsi Sakset

    Play Move    Kivi
    Score Should Be    2    1    0
    Get Text    id=viimeisin-kierros    contains    Tietokone valitsi Kivi

Player Vs Improved AI Plays And Updates Score
    Start Game Mode    Parannettua tekoälyä vastaan
    Score Should Be    0    0    0

    # Improved AI plays Kivi on its first two turns
    Play Move    Paperi
    Score Should Be    1    0    0
    Get Text    id=viimeisin-kierros    contains    Tietokone valitsi Kivi

    Play Move    Kivi
    Score Should Be    1    1    0
    Get Text    id=viimeisin-kierros    contains    Tietokone valitsi Kivi

Ending And Restarting Game Resets Score
    Start Game Mode    Tekoälyä vastaan
    Play Move    Sakset
    Score Should Be    1    0    0

    Click    button:has-text("Lopeta peli")
    Get Text    id=peli-ohi    contains    Kiitos pelaamisesta!
    Get Text    id=peli-ohi    contains    Lopputulos: 1 – 0

    Click    button:has-text("Pelaa uudelleen")
    Score Should Be    0    0    0
    Get Element Count    id=peli-ohi    ==    0

Changing Game Mode Returns To Home Page
    Start Game Mode    Tekoälyä vastaan
    Click    a:has-text("Vaihda pelimuotoa")
    Get Text    h2    ==    Valitse pelimuoto

Invalid Move Returns Bad Request And Preserves Score
    Start Game Mode    Tekoälyä vastaan
    Play Move    Sakset
    Score Should Be    1    0    0

    ${headers}=    Create Dictionary    Content-Type=application/x-www-form-urlencoded
    ${response}=    Http    /siirto    method=POST    body=siirto=x    headers=${headers}
    Should Be Equal As Integers    ${response}[status]    400
    Should Contain    ${response}[body]    Virheellinen siirto!

    Reload
    Score Should Be    1    0    0

Invalid Mode Returns Bad Request
    ${headers}=    Create Dictionary    Content-Type=application/x-www-form-urlencoded
    ${response}=    Http    /aloita    method=POST    body=pelimoodi=z    headers=${headers}
    Should Be Equal As Integers    ${response}[status]    400
    Should Contain    ${response}[body]    Virheellinen pelimuoto
