# Vánoční hrátky

Odlehčené cvičení: spusťte připravené vánoční programy a vyzkoušejte, co se stane, když je upravíte. Konkrétní úkoly najdete v komentáři `TODO` na začátku každého programu.

1. **SignSimpleTree**: stromeček z textových znaků. Zvětšete ho, změňte znaky a přejmenujte nečitelné proměnné.
2. **SignAdvancedTree**: blikající barevný stromeček v terminálu. Přidejte další barvy světýlek.
3. **IconChristmasTree**: stromeček s ozdobami, který se dá ovládat parametry z příkazové řádky. Vyzkoušejte parametry a přidejte barvy ozdob.
4. **Fractal**: stromeček kreslený rekurzí. Měňte jednotlivé parametry a sledujte, jak se strom mění.
5. **Card**: přání s ozdobeným stromkem a měsícem. Přidejte ozdoby a změňte text přání.
6. **CardWithStar**: přání s hvězdnou oblohou. Změňte hvězdy a přidejte pod stromek dárky.

## Dokumentace

Programy SignSimpleTree, SignAdvancedTree a IconChristmasTree kreslí do terminálu. Barvy se zobrazí jen ve skutečném terminálu, ne v obyčejném výstupním okně. Fractal, Card a CardWithStar otevřou vlastní okno s želví grafikou (turtle).

SignAdvancedTree potřebuje balíčky `termcolor` a `colorama`. Jsou vypsané v souboru `requirements.txt`.

Programy s nekonečnou smyčkou ukončíte klávesami `Ctrl+C`.

### Visual Studio Code

1. Nainstalujte rozšíření **Python** (VS Code ho po otevření složky sám nabídne).
2. Otevřete složku repozitáře: **File → Open Folder**.
3. Vyberte interpret Pythonu: `Ctrl+Shift+P` → **Python: Select Interpreter**.
4. Otevřete terminál (**Terminal → New Terminal**) a nainstalujte balíčky:
   ```
   py -m pip install -r requirements.txt
   ```
5. Otevřete soubor programu a spusťte ho tlačítkem ▷ **Run Python File** vpravo nahoře. Program poběží v integrovaném terminálu, barvy fungují bez dalšího nastavení.

### Visual Studio

1. Ve **Visual Studio Installer** musí být nainstalovaná sada **Vývoj v Pythonu** (Python development).
2. Otevřete složku repozitáře: **Soubor → Otevřít → Složka** (File → Open → Folder).
3. Nainstalujte balíčky: **Zobrazit → Další okna → Prostředí Pythonu** (View → Other Windows → Python Environments), vyberte prostředí, na kartě **Packages (PyPI)** vyhledejte `termcolor` a nainstalujte ho. Totéž zopakujte pro `colorama`.
4. V **Průzkumníku řešení** klikněte pravým tlačítkem na soubor programu a zvolte **Set as Startup Item** (Nastavit jako spouštěcí položku).
5. Spusťte program klávesami `Ctrl+F5` (Spustit bez ladění). Program se otevře ve vlastním okně konzole, barvy fungují. Po skončení okno počká na stisk klávesy.

### PyCharm

1. Nainstalujte balíčky: **Settings → Project → Python Interpreter → +**, vyhledejte `termcolor` a `colorama`.
![packages](/instalace_package.png)
2. Pro každý program nastavte v **Run → Edit Configurations** volbu **Emulate terminal in output console**. V novějších verzích ji najdete pod **Modify options** v sekci Python.
![console](/nastaveni_console.png)

### Spuštění s parametry

IconChristmasTree přijímá parametry z příkazové řádky. Spusťte ho z terminálu ve složce repozitáře (ve Visual Studiu přes **Zobrazit → Terminál**):

```
py IconChristmasTree/ChristmasTreeTerminal.py -t
py IconChristmasTree/ChristmasTreeTerminal.py -s 21
```

Parametr `-t` přizpůsobí stromeček velikosti terminálu, `-s` nastaví výšku. Přehled všech parametrů vypíše `-h`.

### Zdroje
* https://github.com/chicolucio/terminal-christmas-tree/blob/master/terminal_tree.py
* https://github.com/plainoldcheese/MerryChristmas
* https://codeloop.org/python-merry-christmas-code-with-turtle-graphic/
* https://pythoncircle.com/post/387/python-script-6-wishing-merry-christmas-using-python-turtle/
* https://www.codestudyblog.com/sfb20b2/0305131151.html

## Licence

© Adam Fišer. Zadání cvičení je dostupné pod licencí [CC BY-NC-SA 4.0](LICENSE): uveďte autora a odkaz na zdroj, neužívejte komerčně, odvozená díla šiřte pod stejnou licencí.

Startovací kód a testy jsou pod licencí [MIT](LICENSE-CODE). Vlastní řešení zůstává dílem svého autora.
