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

    ${csrf_token}=    Get Attribute    form.move-buttons input[name="csrf_token"]    value
    ${headers}=    Create Dictionary    Content-Type=application/x-www-form-urlencoded
    ${response}=    Http    /siirto    method=POST    body=csrf_token=${csrf_token}&siirto=x    headers=${headers}
    Should Be Equal As Integers    ${response}[status]    400
    Should Contain    ${response}[body]    Virheellinen siirto!

    Reload
    Score Should Be    1    0    0

Invalid Mode Returns Bad Request
    ${csrf_token}=    Get Attribute    form.mode-list input[name="csrf_token"]    value
    ${headers}=    Create Dictionary    Content-Type=application/x-www-form-urlencoded
    ${response}=    Http    /aloita    method=POST    body=csrf_token=${csrf_token}&pelimoodi=z    headers=${headers}
    Should Be Equal As Integers    ${response}[status]    400
    Should Contain    ${response}[body]    Virheellinen pelimuoto

Invalid Csrf Token Is Forbidden
    ${headers}=    Create Dictionary    Content-Type=application/x-www-form-urlencoded
    ${response}=    Http    /aloita    method=POST    body=csrf_token=virheellinen&pelimoodi=a    headers=${headers}
    Should Be Equal As Integers    ${response}[status]    403

Game Ends At Three Wins With At Least Two Win Lead
    Start Game Mode    Ihmistä vastaan

    Play PvP Round    Kivi    Kivi
    Play PvP Round    Kivi    Sakset
    Play PvP Round    Kivi    Sakset
    # 2-0 has a 2-win lead, but fewer than 3 wins -> game must continue
    Score Should Be    2    1    0
    Get Element Count    id=peli-ohi    ==    0
    Get Element Count    button.move-button    ==    3

    Play PvP Round    Kivi    Sakset
    Score Should Be    3    1    0
    Get Text    id=peli-ohi    contains    Pelaaja 1 voitti pelin!
    Get Text    id=peli-ohi    contains    Lopputulos: 3 – 0 (Tasapelit: 1)
    Get Element Count    button.move-button    ==    0

Game Ends At Three To One
    Start Game Mode    Ihmistä vastaan

    Play PvP Round    Kivi    Sakset
    Play PvP Round    Kivi    Sakset
    Play PvP Round    Kivi    Paperi
    Score Should Be    2    0    1
    Get Element Count    id=peli-ohi    ==    0

    Play PvP Round    Kivi    Sakset
    Score Should Be    3    0    1
    Get Text    id=peli-ohi    contains    Pelaaja 1 voitti pelin!
    Get Text    id=peli-ohi    contains    Lopputulos: 3 – 1
    Get Element Count    button.move-button    ==    0

Game Continues Without Two Win Lead Until Player 1 Wins Five To Three
    Start Game Mode    Ihmistä vastaan

    # Reach 2-2
    Play PvP Round    Kivi    Sakset
    Play PvP Round    Kivi    Paperi
    Play PvP Round    Kivi    Sakset
    Play PvP Round    Kivi    Paperi
    Score Should Be    2    0    2
    Get Element Count    id=peli-ohi    ==    0

    # 3-2: 3 wins, but only 1-win lead -> game must continue
    Play PvP Round    Kivi    Sakset
    Score Should Be    3    0    2
    Get Element Count    id=peli-ohi    ==    0
    Get Element Count    button.move-button    ==    3

    # 3-3 -> still active
    Play PvP Round    Kivi    Paperi
    Score Should Be    3    0    3
    Get Element Count    id=peli-ohi    ==    0

    # 4-3 -> still active
    Play PvP Round    Kivi    Sakset
    Score Should Be    4    0    3
    Get Element Count    id=peli-ohi    ==    0

    # 5-3 -> 2-win lead -> Player 1 wins
    Play PvP Round    Kivi    Sakset
    Score Should Be    5    0    3
    Get Text    id=peli-ohi    contains    Pelaaja 1 voitti pelin!
    Get Text    id=peli-ohi    contains    Lopputulos: 5 – 3
    Get Element Count    button.move-button    ==    0

Game Continues At Two To Three And Ends When Player 2 Wins Two To Four
    Start Game Mode    Ihmistä vastaan

    # Reach 2-2
    Play PvP Round    Kivi    Sakset
    Play PvP Round    Kivi    Paperi
    Play PvP Round    Kivi    Sakset
    Play PvP Round    Kivi    Paperi

    # 2-3: Player 2 has 3 wins, but only 1-win lead -> must continue
    Play PvP Round    Kivi    Paperi
    Score Should Be    2    0    3
    Get Element Count    id=peli-ohi    ==    0
    Get Element Count    button.move-button    ==    3

    # 2-4: Player 2 gains 2-win lead -> Player 2 wins
    Play PvP Round    Kivi    Paperi
    Score Should Be    2    0    4
    Get Text    id=peli-ohi    contains    Pelaaja 2 voitti pelin!
    Get Text    id=peli-ohi    contains    Lopputulos: 2 – 4
    Get Element Count    button.move-button    ==    0

Game Ends When Computer Reaches Three Wins With Two Win Lead
    Start Game Mode    Tekoälyä vastaan

    # Simple AI cycles: Paperi, Sakset, Kivi
    Play Move    Kivi
    Play Move    Paperi
    Score Should Be    0    0    2
    Get Element Count    id=peli-ohi    ==    0

    Play Move    Sakset
    Score Should Be    0    0    3
    Get Text    id=peli-ohi    contains    Tietokone voitti pelin!
    Get Text    id=peli-ohi    contains    Lopputulos: 0 – 3
    Get Element Count    button.move-button    ==    0

Exit Button On Main Menu Stops The Game Process
    [Teardown]    Run Keywords    Stop Application    5003    AND    Close Current Session
    Start Application    5003
    Go To    http://127.0.0.1:5003
    Click    button:has-text("Sulje sovellus")
    Get Text    id=sovellus-suljettu    contains    Pelipalvelin on pysäytetty
    Wait Until Application Stopped    5003


