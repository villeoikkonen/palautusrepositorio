*** Settings ***
Library           Browser
Library           OperatingSystem
Library           Process
Suite Setup       Start Web App And Browser
Suite Teardown    Terminate All Processes
Test Setup        Open Game In Fresh Context
Test Teardown     Close Context

*** Variables ***
${APP_URL}        http://127.0.0.1:5001
${HEADLESS}       ${TRUE}
${SERVER_LOG}     ${OUTPUT DIR}${/}web-server.log

*** Test Cases ***
Two Players Reveal Moves Only After Both Choose
    Press Game Button    Ihmistä vastaan
    FOR    ${move}    IN    k    p    s
        Move Illustration Should Be Loaded    css=button[value="${move}"] img    ${move}
    END
    Press Game Button    Kivi
    Get Text    css=#move-title    ==    Pelaaja 2, valitse siirtosi
    Get Element Count    css=#round-choices    ==    0
    Score Should Be    0    Pelaaja 2    0    0

    Press Game Button    Sakset
    Round Choices Should Be    Kivi    Sakset
    Move Illustration Should Be Loaded    css=#round-choices div:first-child img    k
    Move Illustration Should Be Loaded    css=#round-choices div:last-child img    s
    Get Text    text=Pelaaja 1 voitti kierroksen.    ==    Pelaaja 1 voitti kierroksen.
    Score Should Be    1    Pelaaja 2    0    0
    Get Text    css=#move-title    ==    Pelaaja 1, valitse siirtosi

Basic AI Cycles Through Its Moves And Updates The Score
    Press Game Button    Tekoälyä vastaan
    Press Game Button    Kivi
    Round Choices Should Be    Kivi    Paperi
    Score Should Be    0    Tekoäly    1    0

    Press Game Button    Kivi
    Round Choices Should Be    Kivi    Sakset
    Score Should Be    1    Tekoäly    1    0

    Press Game Button    Kivi
    Round Choices Should Be    Kivi    Kivi
    Score Should Be    1    Tekoäly    1    1

New Game Resets The Score And Improved AI
    Press Game Button    Parannettua tekoälyä vastaan
    Press Game Button    Kivi
    Press Game Button    Paperi
    Press Game Button    Paperi
    Press Game Button    Paperi
    Round Choices Should Be    Paperi    Sakset
    Score Should Be    2    Tekoäly    1    1

    Press Game Button    Uusi peli
    Get Text    css=h2    ==    Valitse pelimuoto
    Press Game Button    Parannettua tekoälyä vastaan
    Score Should Be    0    Tekoäly    0    0
    Get Element Count    css=#round-choices    ==    0
    Press Game Button    Kivi
    Round Choices Should Be    Kivi    Kivi
    Score Should Be    0    Tekoäly    0    1

Three Wins With A Two-Win Lead Ends The Match
    Press Game Button    Tekoälyä vastaan
    Press Game Button    Kivi
    Press Game Button    Paperi
    Score Should Be    0    Tekoäly    2    0
    Get Element Count    css=#match-result    ==    0

    Press Game Button    Paperi
    Press Game Button    Kivi
    Score Should Be    1    Tekoäly    3    0
    Get Text    css=#match-result    ==    Tekoäly voitti pelin!
    Get Element Count    css=button[name="move"]    ==    0

    Press Game Button    Uusi peli
    Press Game Button    Tekoälyä vastaan
    Score Should Be    0    Tekoäly    0    0

*** Keywords ***
Start Web App And Browser
    ${python}=    Evaluate    sys.executable
    Start Process    ${python}    ${CURDIR}${/}..${/}web.py
    ...    stdout=${SERVER_LOG}    stderr=STDOUT
    Wait Until Keyword Succeeds    5 s    100 ms    Web App Should Be Listening
    New Browser    chromium    headless=${HEADLESS}

Web App Should Be Listening
    ${log}=    Get File    ${SERVER_LOG}
    Should Contain    ${log}    Running on ${APP_URL}
    Process Should Be Running

Open Game In Fresh Context
    New Context
    New Page    ${APP_URL}

Press Game Button
    [Arguments]    ${label}
    Click    css=button:text-is("${label}")

Round Choices Should Be
    [Arguments]    ${first}    ${second}
    Get Text    css=#round-choices div:first-child dd    ==    ${first}
    Get Text    css=#round-choices div:last-child dd    ==    ${second}

Move Illustration Should Be Loaded
    [Arguments]    ${selector}    ${move}
    Get Attribute    ${selector}    src    ==    /static/moves/${move}.svg
    Get Property    ${selector}    naturalWidth    >    ${0}

Score Should Be
    [Arguments]    ${first}    ${opponent}    ${second}    ${draws}
    Get Text    css=#score-title + p    ==    Pelaaja 1: ${first} · ${opponent}: ${second} · Tasapelit: ${draws}
