import glob;
import pdfplumber

with (
    pdfplumber.open(glob.glob("*Hausgeldabrechnung*.pdf")[0]) as hausgeld,
    pdfplumber.open(glob.glob("*Wärmekostenabrechnung*.pdf")[0]) as heizkosten,
    open("Betriebskostenabrechnung.js", "w", encoding="utf-8") as f
):
    f.write("document.writeln(`<textarea id='hausgeld' cols='200' readonly>\n")
    for page in hausgeld.pages:
        t = page.extract_text()
        if t:
            f.write(t)

    f.write("\n</textarea>`);\n")
    f.write("document.writeln(`<textarea id='heizkosten' cols='200' readonly>\n")
    for page in heizkosten.pages:
        t = page.extract_text()
        if t:
            f.write(t)

    f.write("\n</textarea>`);\n")
