print("//Importowanie bibliotek")
import pandas as pd #Niepotrzebny import spowalniający kod
print("//Deklarowanie planszy")
sud = [[1," ",7," "," ",6,4,5," "],[" ",2,5,3,4," "," "," ",8],[" ",6," "," "," ",1," ",7," "],[" ",5,3," "," "," "," ",2,9],[6,1," "," "," ",9,8," "," "],[" "," "," ",6," ",2," "," ",7],[" "," ",1," ",9,3,2," "," "],[" "," ",8," "," "," "," "," "," "],[" ",4," "," ",7,8,5,9,1]]
print("//Rysowanie planszy")
for x in sud: #/\ zbyt długi array który został zadeklarowny ręcznie zamiast przez funkcję
#class plansza #Lazy Class clasa stworzona i nieużywana

  print("["+str(x[0])+"] "+"["+str(x[1])+"] ["+str(x[2])+"] ["+str(x[3])+"] ["+str(x[4])+"] ["+str(x[5])+"] ["+str(x[6])+"] ["+str(x[7])+"] ["+str(x[8])+"]\n")
  wynik = 0 #niepotrzebna zmienna nigdy nie używana
wygrana = False
while wygrana == False:#Brak objaśniania działania kodu
  print("//Pobieranie wartości")
  inp = input("Wpisz kordynaty i liczbę: ") #Brak feryfikacji poprawności danych wejściowych
  try:#mechanizn wyjątków
    print("//Sprawdzanie danych wejściowych")
    x = int(inp[0])-1
    y = int(inp[1])-1#Błędy konfersji
    z = int(inp[2])
  except:
    print("Błędne dane wejściowe")

  print("//Sprawdzanie i wykonywanie akcji")
  if sud[x][y] == " ":#Sprawdzanie pustych zmiennych
    sud[x][y] = z
  elif sud[x][y] != " " and z == 0:#Wielostopniowe wyrażenia warunkowe
    sud[x][y] = " "
  licz = 0
  for x in sud:
    for z in x: #Speaking Code Principle - magiczne liczby nie wiadomo co znaczą
      if z != " ":
        licz+=1
  print("//Sprawdzanie potencjalnej wygranej")
  if licz == 81: #Zbyt długa i nieczytelna instrukcja warunkowa
      sum = 0
      for x in sud:
        for z in x:
          sum+=z
          print("//Sprawdzanie poprawności rozwiązania")
          if sum == 405 and sud[1] == [1,3,7,9,8,6,4,5,2]:
            wygrana = True
            print("Gratulacje")#Brak breaków i continue
#Kod nie jest podzielony na metody
  for x in sud:
    print("["+str(x[0])+"] "+"["+str(x[1])+"] ["+str(x[2])+"] ["+str(x[3])+"] ["+str(x[4])+"] ["+str(x[5])+"] ["+str(x[6])+"] ["+str(x[7])+"] ["+str(x[8])+"]\n") #Don't Repeat Yourself - kopowiowanie pętli zamast użycia funkcji

  #5 kategorii błędów obliczeniowych
#Błędy danych wejściowych
#Błędy reprezentacji
#Błędy obcięcia
#Błędy zaokrągleń
#Błędy konwersji


from glob import glob
from os import rename
file = '/content/sample_data/mnist_test.csv'
typ = str(input("Podaj nowe rozszerzenie: "))
plik = file.split(".")
plik[1] = "."+typ
s = ""
x = s.join(plik)
rename(file,x)
print(x)