# Opis Projektu

W projekcie zrealizowano dwa niezależne zadania dotyczące testowania oprogramowania:

1. **String Calculator (`Main.py`, `Tests.py`)** 
   Zawiera funkcję `add(s)`, która przyjmuje ciąg znaków, a następnie sumuje zawarte w nim liczby (obsługując separatory w postaci przecinków i znaków nowej linii). Przygotowano dla niej testy jednostkowe przy użyciu biblioteki `unittest`, które sprawdzają zarówno poprawne wyniki, jak i rzucanie wyjątków `ValueError` przy nieprawidłowych danych wejściowych.

2. **Testy UI z Selenium (`Selenium.py`)** 
   Skrypt automatyzujący w przeglądarce (WebDriver Edge) wykorzystany do przetestowania strony logowania USOS PWr. Sprawdza, czy można poprawnie wpisać tekst do pola nazwy użytkownika oraz weryfikuje funkcjonowanie powiązanego z nim przycisku do czyszczenia zawartości pola.
