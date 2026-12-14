# Polish (pl) UI glossary and style

The reference for the Polish tables in `crates/ibis-office-base/i18n/pl/`. Drafted with machine
translation (Claude), then reviewed by a native speaker. Terms follow the vocabulary Polish users
know from office suites; the wording is our own.

## Style

- **Address:** informal second person singular, as in current Polish office software: "Czy chcesz
  zapisać zmiany?", "Kliknij lub przeciągnij…". Possessives in lower case ("twój", "twoje").
- **Commands** (menu items, buttons): imperative, 2nd person singular: Zapisz, Otwórz, Wstaw, Usuń,
  Kopiuj, Wklej, Zamknij. **Ribbon tabs and menus**: nouns: Plik, Edycja, Widok, Wstawianie.
- **Capitalization:** sentence case (only the first word and proper names capitalized):
  "Zapisz jako", "Ustawienia strony", not "Zapisz Jako".
- **Quotes:** Polish quotation marks „…” (U+201E, U+201D); nested: «…» is not used, use ‚…’ only if
  unavoidable.
- **Ellipsis:** keep the single character `…` where English has it (a command that opens a dialog).
- **Placeholders:** `{name}` kept exactly; word order is free. Numbers with units: non-breaking
  space is not required (the UI wraps rarely), keep a normal space.
- **Decimal separator in examples:** comma (0,5), as the Polish locale writes numbers.
- **Plurals:** counted keys have `#one` (1), `#few` (2–4, 22–24, … but not 12–14) and `#many`
  (0, 5–21, 25–31, …, 12–14). Example: 1 kolumna, 2 kolumny, 5 kolumn.
- **ibisOffice's own views** are named by the document type, not by third-party product names:
  dokument (.docx), skoroszyt (.xlsx), prezentacja (.pptx).
- **File types of other products** use the usual Polish file-type names: „Dokument programu Word
  (.docx)”, „Skoroszyt programu Excel (.xlsx)”, „Prezentacja programu PowerPoint (.pptx)”,
  „Otwórz w programie Word”.
- **Worksheet function names** stay in English (they are what the formula takes), with a Polish
  description: „SUM (Suma)”, „VLOOKUP (Wyszukaj pionowo)”.
- **Access keys** (`access.*`): the English letters, as in every other language of ibisOffice, so the
  keys stay the same whatever the UI language. Where the letter is not in the Polish label, the menu
  appends it as "(X)".
- **Access-key markup** in labels (`&Usuń hasło`): put the `&` before an ASCII letter of the Polish
  word.

## Terms

| English | Polish | Notes |
|---|---|---|
| File / Edit / View / Insert / Format / Tools / Help | Plik / Edycja / Widok / Wstaw / Format / Narzędzia / Pomoc | classic menu bar |
| Home (tab) | Narzędzia główne | |
| Insert (tab) | Wstawianie | ribbon tab; the menu is "Wstaw" |
| Design / Layout / Page Layout | Projektowanie / Układ / Układ strony | |
| References / Mailings / Review | Odwołania / Korespondencja / Recenzja | |
| Formulas / Data | Formuły / Dane | |
| Transitions / Animations / Slide Show | Przejścia / Animacje / Pokaz slajdów | |
| ribbon / toolbar / status bar | wstążka / pasek narzędzi / pasek stanu | |
| pane / task pane / sidebar | okienko / okienko zadań / panel boczny | |
| dialog (box) | okno dialogowe | |
| settings / options / preferences | ustawienia / opcje / preferencje | |
| document / workbook / worksheet / sheet / presentation | dokument / skoroszyt / arkusz / arkusz / prezentacja | |
| slide / slide master / layout / notes | slajd / wzorzec slajdów / układ / notatki | |
| speaker notes / Presenter View / handout | notatki prelegenta / widok prezentera / materiały informacyjne | |
| cell / row / column / range | komórka / wiersz / kolumna / zakres | |
| formula / function / argument | formuła / funkcja / argument | |
| chart / series / axis / legend / data label | wykres / seria / oś / legenda / etykieta danych | |
| PivotTable / PivotChart / slicer / timeline | tabela przestawna / wykres przestawny / fragmentator / oś czasu | |
| AutoFilter / sort / filter | Autofiltr / sortuj / filtr | |
| conditional formatting / data validation | formatowanie warunkowe / poprawność danych | |
| Goal Seek / Scenario Manager / Data Table / Solver | Szukaj wyniku / Menedżer scenariuszy / Tabela danych / Solver | |
| Flash Fill / Fill Handle | Wypełnianie błyskawiczne / uchwyt wypełniania | |
| named range / name manager | nazwany zakres / Menedżer nazw | |
| freeze panes | zablokuj okienka | |
| paragraph / line / page / section / column (text) | akapit / wiersz / strona / sekcja / kolumna (łam) | |
| font / font size / bold / italic / underline / strikethrough | czcionka / rozmiar czcionki / pogrubienie / kursywa / podkreślenie / przekreślenie | |
| style / theme / variant | styl / motyw / wariant | |
| header / footer / page number | nagłówek / stopka / numer strony | |
| footnote / endnote | przypis dolny / przypis końcowy | |
| table of contents / index / caption / cross-reference | spis treści / indeks / podpis / odsyłacz | |
| bookmark / hyperlink / field | zakładka / hiperłącze / pole | |
| comment / note / reply / resolve | komentarz / notatka / odpowiedz / rozwiąż | |
| track changes / accept / reject | śledzenie zmian / zaakceptuj / odrzuć | |
| mail merge / recipient | korespondencja seryjna / adresat | |
| content control | formant zawartości | |
| shape / text box / picture / icon / SmartArt / WordArt | kształt / pole tekstowe / obraz / ikona / SmartArt / WordArt | |
| equation | równanie | |
| ink / pen / highlighter / eraser | pismo odręczne / pióro / zakreślacz / gumka | |
| fill / outline / effect / shadow / glow / reflection | wypełnienie / kontur / efekt / cień / poświata / odbicie | |
| group / ungroup / bring forward / send backward | grupuj / rozgrupuj / przesuń do przodu / przesuń do tyłu | |
| align / distribute / rotate / flip | wyrównaj / rozłóż / obróć / przerzuć | |
| crop / compress / reset | przytnij / kompresuj / resetuj | |
| zoom / zoom in / zoom out | powiększenie / powiększ / pomniejsz | |
| undo / redo / cut / copy / paste / paste special | cofnij / ponów / wytnij / kopiuj / wklej / wklej specjalnie | |
| find / replace / go to / select all | znajdź / zamień / przejdź do / zaznacz wszystko | |
| save / save as / export / print / close | zapisz / zapisz jako / eksportuj / drukuj / zamknij | |
| recent / new / open / template | ostatnie / nowy / otwórz / szablon | |
| read-only / protected / password / encrypt | tylko do odczytu / chroniony / hasło / szyfruj | |
| macro | makro | |
| add-in | dodatek | |
| accessibility checker | Sprawdzanie ułatwień dostępu | |
| proofing / spelling / grammar | sprawdzanie / pisownia / gramatyka | |
| AutoCorrect | Autokorekta | |
| AI assistant | asystent AI | |
| infobar | pasek informacyjny | |
| Quick Access Toolbar (customize) | Dostosuj pasek narzędzi | the short name the app uses |

## Default names created in documents

| Key | Polish |
|---|---|
| `docname.sheet` | `Arkusz{n}` |
| `docname.series` | `Seria{n}` |
| `_xlsx.chart-n` | `Wykres {n}` |
| `_docx.picture-n` | `Obraz {n}` |
