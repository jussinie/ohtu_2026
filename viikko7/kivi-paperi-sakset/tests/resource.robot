*** Settings ***
Library    Browser
Library    AppLibrary.py    port=${PORT}


*** Variables ***
${PORT}        5002
${HOME_URL}    http://127.0.0.1:${PORT}


*** Keywords ***
Start Server And Browser
    Start Application
    New Browser    chromium    headless=True

Stop Server And Browser
    Close Browser    ALL
    Stop Application

Open Home Page
    New Context
    New Page    ${HOME_URL}

Close Current Session
    Close Context

Start Game Mode
    [Arguments]    ${mode_name}
    Click    button.mode-button:has(.mode-title:text-is("${mode_name}"))

Play Move
    [Arguments]    ${move_name}
    Click    button.move-button:has-text("${move_name}")

Play PvP Round
    [Arguments]    ${p1_move}    ${p2_move}
    Get Text    .turn-prompt    contains    Ensimmäisen pelaajan vuoro
    Play Move    ${p1_move}
    Get Text    .turn-prompt    contains    Toisen pelaajan vuoro
    Play Move    ${p2_move}

Score Should Be
    [Arguments]    ${p1}    ${ties}    ${p2}
    Get Text    id=ekan-pisteet    ==    ${p1}
    Get Text    id=tasapelit       ==    ${ties}
    Get Text    id=tokan-pisteet   ==    ${p2}
