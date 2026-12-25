# Sprzedaż, reklamy i faktury w jednej tabeli

Sklep internetowy trzyma dane w różnych miejscach: sprzedaż w jednym pliku, koszty reklam w drugim, faktury w PDF-ach. Ten program zbiera je w jedną tabelę i liczy, ile zostało po odjęciu kosztów.

![Jak to działa](etl-schemat.png)

## Jak to działa

1. Wczytuje sprzedaż (CSV), koszty Google Ads i Facebooka (JSON) oraz faktury (PDF).
2. Ujednolica daty, opisy i kwoty.
3. Zapisuje wszystko w bazie i pokazuje bilans.

To projekt do nauki na przykładowych danych. Odczyt faktur przez AI jest na razie symulowany.

## Technologie

Python, pandas, SQLite
