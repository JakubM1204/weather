import matplotlib.pyplot as plt


#x = [1,2,3,4,5]
#y = [10,15,13,20,17]


# 1. Wykres liniowy

#plt.plot(
#    x,
#    y,
#    color="green",
#    linewidth=3,
#    marker="o",
#    markersize=10, ) # wybór wykresu
#plt.title("Wykres liniowy")
#plt.xlabel("Numer dnia")
#plt.ylabel("Wartość sprzedaży")
#plt.show() # przywołanie / aktywowanie wykresu

#produkty = ["A", "B", "C", "D"]
#wyniki = [12, 19, 7, 15]
#plt.bar(produkty, wyniki)
#plt.barh(produkty, wyniki)
#plt.title("Wykres słupkowy")
#plt.xlabel("Produkty")
#plt.ylabel("liczba sztuk")
#plt.show()

#oceny = [2,4,5,2,3,4,5,4,3,2,3,4,5]

#plt.hist(oceny, bins=4)
#plt.title("Histograma oceny")
#plt.xlabel("Oceny")
#plt.ylabel("Liczba wystąpień")
#plt.show()

#etykiety = ["Python", "Java", "C++","Javascript"]
#wartosci = [40,25,15,20]
#plt.pie(wartosci,labels=etykiety, autopct="%1.2f%%")
#plt.title("Udział języków programowania")
#plt.show()

#x = [1,2,3,4,5]
#y = [3,7,4,9,6]
#plt.scatter(x,y)
#plt.title("Wykres punktowy")
#plt.xlabel("Liczba godzin nauki")
#plt.ylabel("Ilość pkt na teście")
#plt.show()

#dni = [1,2,3,4,5]
#sprzedaz = [10,12,15,14,18]
#koszty = [6,7,8,7,9]

#plt.plot(dni, sprzedaz, label="sprzedaz")
#plt.plot(dni, koszty, label="koszty")
#plt.title("Sprzedaż i koszty")
#plt.xlabel("Dzień")
#plt.ylabel("Kwota")
#plt.legend()
#plt.ylim(top=100, bottom=-30)
#plt.show()

#dni = ("Poniedziałek","Wtorek","Środa","Czwartek","Piątek")
#wartości = [11,14,9,6,12]

#plt.plot(x,y)
#plt.grid(True)
#plt.xlabel("Dzień tygodnia")
#plt.ylabel("")

#Zadanie 1 Matplotlib
#Stwórz wykres liniowy, który pokaże sprzedaż sklepu w kolejnych dniach tygodnia.
#Na wykresie:
#dodaj tytuł
#opisz oś X i Y
#dodaj markery w punktach
#dni = ["Pon", "Wt", "Śr", "Czw", "Pt", "Sob", "Nd"]
#sprzedaz = [120, 150, 180, 160, 170, 210, 190]
#plt.plot(dni, sprzedaz, marker='o', linestyle='-', color='blue')

#plt.title("Sprzedaż sklepu w dniach tygodnia")
#plt.xlabel("Dzień tygodnia")
#plt.ylabel("Sprzedaż (szt.)")
#plt.grid(True)
#plt.show()

#Zadanie 2 Matplotlib
#Stwórz wykres słupkowy, który pokaże sprzedaż czterech produktów.
#Na wykresie:dodaj tytuł, opisz osie

produkty = ["Laptop", "Tablet", "Telefon", "Monitor"]
sprzedaz = [25, 18, 40, 12]
plt.bar(produkty, sprzedaz, color="skyblue")

plt.title("Sprzedaż produktów")
plt.xlabel("Produkt")
plt.ylabel("Liczba sprzedanych sztuk")
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.show()

#Zadanie 3 Matplotlib
#Oto wyniki testu studentów. Stwórz histogram, który pokaże rozkład wyników.

wyniki = [45, 50, 52, 48, 60, 70, 65, 55, 58, 62, 75, 80, 78, 85, 90]
plt.hist(wyniki, bins=7, color="lightgreen", edgecolor="black")

plt.title("Rozkład wyników testu studentów")
plt.xlabel("Wynik")
plt.ylabel("Liczba studentów")

plt.grid(axis='y', linestyle='--', alpha=0.6)

plt.show()