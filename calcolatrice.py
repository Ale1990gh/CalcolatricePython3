
# variabili globali
scenario = "0"
nome = ""
risultato = 0

scenari = {
   # id : descrizione
    "0" : "avvio",
    "1" : "altra operazione con risultato",
    "2" : "nuova operazione",
    "3" : "altra operazione con risultato e cambio segno",
    "4" : "verifica numero primo",
    "5" : "applicare\\rimuovere\\calcolare l'IVA"
}

scenari_opzionali = {
    "6" : {
      "descrizione" : "arrotondamento",
      "continua_scenario" : ("1","3","4")
    },
    "7" : {
      "descrizione" : "arrotondamento_per_eccesso",
      "continua_scenario" : ("6")
    },
    "8" : {
      "descrizione" : "arrotondamento_per_difetto",
      "continua_scenario" : ("6")
    },
    "9" : {
      "descrizione" : "applicazione iva",
      "continua_scenario" : ("5")
    },
    "10" : {
      "descrizione" : "rimozione iva",
      "continua_scenario" : ("5")
    },
    "11" : {
      "descrizione" : "calcolo iva",
      "continua_scenario" : ("5")
    }
}

operazioni = {
    "1" : {
      "nome" : "somma",
      "simbolo_it" : "+",
      "simbolo_py" : "+"
    },
    "2" : {
      "nome" : "sottrazione",
      "simbolo_it" : "-",
      "simbolo_py" : "-"
    },
    "3" : {
      "nome" : "moltiplicazione",
      "simbolo_it" : "x",
      "simbolo_py" : "*"
    },
    "4" : {
      "nome" : "divisione",
      "simbolo_it" : ":",
      "simbolo_py" : "/"
    },
    "5" : {
      "nome" : "elevamento a potenza di N",
      "simbolo_it" : "^",
      "simbolo_py" : "x ** n"
    },
    "6" : {
      "nome" : "radice in base N",
      "simbolo_it" : "V",
      "simbolo_py" : "x ** (1 / n)"
    },
    "7" : {
      "nome" : "percentuale\\proporzione",
      "simbolo_it" : "%",
      "simbolo_py" : "None"
    }
}

elenco = [operazione["simbolo_it"] for operazione in operazioni.values()]

def saluta():
    nome = inserimento("Come ti chiami ?\nnome_utente : ")
    print("\nCiao " + str(nome) + "!\nBenvenuto !\n")
    return nome # "nome" è una variabile globale e da questo momento il suo valore è visibile per la durata dell'esecuzione dello script python.

def inserimento(domanda, opzioni = None):
    valorizzazione = input(domanda)
    if opzioni is not None:
        valorizzazione = valida(valorizzazione, opzioni)
    return valorizzazione

def valida(var, criterio = None):
    try:
        match criterio:
            case "int_float":
                var = conversione_virgola(var)
                if type(var) not in (int, float):
                    raise Exception("Errore validazione : " + str(var))
                var = virgola_zero_to_int(var)
            case "y_n":
                if var not in ("y", "n"):
                    raise Exception("Risposta non prevista.")
            case "1_2":
                if var not in ("1", "2"):
                    raise Exception("Risposta non prevista.")
            case "elenco":
                if var not in elenco:
                    raise Exception("Errore: richiesto \" " + var + " \"")
            case "scenario":
                if var not in ("1","2","3","4","5","6"):
                    raise Exception("Errore scenario, richiesto : \"" + var + "\"")
            case _: # case None:
                raise Exception("Errore caso validazione non previsto.")
    except:
        print("Errore validazione.")
    return var

def valore_num1(scenario):
    if scenario in ("0","2"):
        num1 = inserimento("Inserire primo numero: ", "int_float")
    elif scenario in ("1","3","4","5","6"):#*
        num1 = risultato
        if type(num1) is not int:
            domanda_arrotondamento = inserimento("Vuoi arrotondare il numero " + str(num1) + " ?\n \"y\" : Yes(Sì)\n oppure\n \"n\" : No(No).\nscelta : ", "y_n")
            if domanda_arrotondamento == "y" and type(num1) is float:
                num1 = arrotondamento(num1)
        if scenario == "3":
            num1 = cambio_segno(num1)
    print("primo numero : " + str(num1))
    return num1

def conversione_virgola(num):
    if num.find(","):
        num = num.replace(",", ".")
        num = float(str(num))
    return num

def virgola_zero_to_int(num):
    if str(num).endswith(".0") or str(num).find(".") == -1:
        num = int(num)
    else:
        num = float(num)
    return num

def arrotondamento(num):
    arrotondamento = inserimento("Come vuoi arrotondare il numero " + str(num) + " ?\n \"1\" : per eccesso\n oppure\n \"2\" : per difetto.\nscelta : ", "1_2")
    decimale = split_float(num)
    differenza_decimale = get_differenza_decimale(decimale)
    # differenza_decimale = float(differenza_decimale) # TODO ?
    if arrotondamento == "1":# import math.ceil(num)
        num = num + 1 - float(differenza_decimale)
        num = virgola_zero_to_int(num)
    elif arrotondamento == "2":# import math.floor(num)
        num = arrotondamento_difetto(num, differenza_decimale)
    else:
        print("Errore")
    return num

def split_float(num):
    return str(num).split(".")

def get_differenza_decimale(decimale):
    return "0." + str(int(decimale[1]))

def arrotondamento_difetto(num, differenza_decimale):
    num = num - float(differenza_decimale)
    num = virgola_zero_to_int(num)
    return num

def valore_richiesta():
    richiesta = inserimento("Quale operazione vuoi richiedere (digitare uno dei seguenti valori : " + str(elenco) + ") ?\nscelta : ", "elenco")
    return richiesta

def valore_num2():
    num2 = inserimento("Inserire secondo numero: ", "int_float")
    print("secondo numero : " + str(num2))
    return num2

def calcolo(num1, richiesta, num2):
    try:
        match richiesta:
            case "+":
                risultato = num1 + num2
                stampa(num1, richiesta, num2, risultato)
            case "-":
                if type(num1) is float or type(num2) is float:
                    num1 = float(num1)
                    num2 = float(num2)
                risultato = num1 - num2
                stampa(num1, richiesta, num2, risultato)
            case "x":
                if type(num1) is int and type(num2) is int:
                    if num1 == 0 or num2 == 0:
                        risultato = 0
                    elif num1 > 0 and num2 > 0:
                        risultato = moltiplicazione(array_multidimensionale(num1, num2))
                    elif num1 < 0 or num2 < 0:
                        if num1 < 0 and num2 > 0:
                            num1 = cambio_segno(num1)
                        elif num1 > 0 and num2 < 0:
                            num2 = cambio_segno(num2)
                        else:
                            num1 = cambio_segno(num1)
                            num2 = cambio_segno(num2)
                        risultato = moltiplicazione(array_multidimensionale(num1, num2))
                        risultato = cambio_segno(risultato)
                else:
                    risultato = num1 * num2
                stampa(num1, richiesta, num2, risultato)
            case ":":
                quoziente = 0
                try:
                    quoziente = num1 / num2
                    # stampa(num1, richiesta, num2, quoziente) # overloading in python non come in Java
                    decimale = split_float(quoziente)
                    differenza_decimale = get_differenza_decimale(decimale)
                    quoziente = arrotondamento_difetto(quoziente, differenza_decimale)
                    modulo_risultato = num1 % num2
                    stampa(num1, richiesta, num2, quoziente, modulo_risultato)
                except ZeroDivisionError:
                    print("Errore: divisione per zero.")
                risultato = quoziente
            case "^" | "V":
                risultato = elevamento_o_radice(num1, richiesta, num2)
                stampa(num1, richiesta, num2, risultato)
            case "4":
                risultato = analisi_num(num1)
            case "%": # Il prodotto dei medi è uguale al prodotto degli estremi (a : b = c : d segue a × d = b × c)#*
                tipologia = inserimento("Scegli se richiedere semplicemente una percentuale di " + str(num1) + " oppure una proporzione\n \"1\" : percentuale\n oppure\n \"2\" : proporzione.\nscelta : ", "1_2")
                stampa_proporzione(num1, richiesta, num2, tipologia)
                x = 0
                if tipologia == "1":
                    try: # esempio valori: num1 = 2 | num2 = 25 | risultato = 0.5
                        x = (num1 * num2) / 100
                        print("Il " + str(num1) + "% di " + str(num2) + " = " + str(x))
                    except:
                        print("Errore nella operazione richiesta")
                elif tipologia == "2":
                    print("x : " + str(num1) + " = " + str(num2) + " : ?\n")
                    totale_Y = inserimento("Inserire valore per totale_Y\n", "int_float")
                    try:
                        print("num1 : " + str(num1) + ", num2 : " + str(num2) + ", totale_Y : " + str(totale_Y))
                        x = (num1 * num2) / totale_Y # TODO : check coerenza test e stampa_proporzione "2/3 di 24" !
                        stampa_proporzione(num1, richiesta, num2, tipologia, totale_Y)
                        print("x = " + str(x))
                        print("\nI " + str(num1) + "/" + str(num2) + " di " + str(totale_Y) + " è " + str(x))
                    except:
                        print("Errore nella operazione richiesta")
                risultato = x
            case _:
                print("Errore nella richiesta: " + richiesta)
        print("-------------------------------")
    except:
        print("Errore try-catch")
    risultato = virgola_zero_to_int(risultato)
    return risultato

def moltiplicazione(risultato_parziale):
    risultato = 0
    for parziale in risultato_parziale:
        stringa_parziale = ""
        for c in parziale:
            stringa_parziale = stringa_parziale + str(c)
        risultato = risultato + int(stringa_parziale)
        print(risultato)
    return risultato

def crea_lista(indice):
    lista = []
    for n in range(indice):
        lista.append(0)
    print(lista)
    return lista

def array_multidimensionale(num1, num2):
    num1 = str(num1) [::-1] # slice (al contrario)
    num2 = str(num2) [::-1]
    lista = list(()) # crea una lista con il costruttore
    i = 0
    for c2 in num2:
        c2 = int(c2)
        risultato_parziale = crea_lista(i)
        if c2 > 0:
            for c1 in num1:
                c1 = int(c1)
                r = c2 * c1
                print(str(c2) + " x " + str(c1) + " = " + str(r))
                risultato_parziale.append(r)
        else:
            risultato_parziale.append(0)
        risultato_parziale.reverse()
        print(risultato_parziale)
        print("---------------------------------")
        i = i + 1
        lista.append(risultato_parziale)
    return lista

'''
def stampa(num1, richiesta, num2, risultato):
    print(str(num1) + " " + richiesta + " " + str(num2) + " = " + str(risultato))
'''

def elevamento_o_radice(num1, richiesta, num2):
    if richiesta == "^":
        risultato = 1
        for n in range(num2):
            risultato = risultato * num1
    else:
        if num1 > 0:
            risultato = num1 ** (1 / num2)
        elif num1 < 0:
            num1 = num1 * (-2)
            risultato = num1 ** (1 / num2)
            risultato = risultato - (risultato * 2)
    return risultato

def stampa(num1, richiesta, num2, risultato, modulo_risultato = None): # overloading in python
    if modulo_risultato is None or modulo_risultato == 0:
        print(str(num1) + " " + richiesta + " " + str(num2) + " = " + str(risultato))
    else:
        print(str(num1) + " " + richiesta + " " + str(num2) + " = " + str(risultato) + " con il resto di " + str(modulo_risultato) + "\"")

def stampa_proporzione(num1, richiesta, num2, tipologia, totale_Y = None):
    if tipologia == "1":
        print("\nx : totale = percentuale : 100")
        print("100x = totale x percentuale")
        print("x = (totale x percentuale) : 100\n")
    elif tipologia == "2":
        print("\nx : totale_X = y : totale_Y")
        if totale_Y is not None:
            print("x : " + str(num1) + " = " + str(num2) + " : " + str(totale_Y))
            print(str(totale_Y) + "x = " + str(num1) + " x " + str(num2))
            print("x = (" + str(num1) + " x " + str(num2) + ") : " + str(totale_Y))

def valore_scenario():
    scenario = inserimento("Come vuoi proseguire " + nome + " ? " +
    " \n \"1\": altra operazione con " + str(risultato) +
    " \n \"2\": nuova operazione" +
    " \n \"3\": altra operazione con " + str(risultato) + " e cambio segno" +
    " \n \"4\": fare l'analisi del numero " + str(risultato) +
    " \n \"5\": applicare\\rimuovere\\calcolare l'iva" +
    " \n \"6\": calcolo percentuale o proporzione" +
    " \n scelta : ", "scenario")
    #elif scenario == 6:
    #    import sys.exit(1)
    return scenario

def cambio_segno(num):
    num = num - (num * 2) # N x (-1)
    return num

def analisi_num(num):
    is_num_primo_verificabile = num_primo_verificabile(num)
    numero_pari_composto = False
    if is_num_primo_verificabile == True:
        is_num_primo = False
        check_pari = virgola_zero_to_int(num / 2) # check_pari = (0,2,4,6,8) # tuple
        if type(check_pari) is int: # if str(num).endswith(check_pari): #es. 1) 6:2 = 3 | 2) 11:2 = 6,5 ##es. 1) 22:2 = 11
            print("-\xc8 un numero pari") # \xc8 = È
            numero_pari_composto = True
        else:
            print("-\xc8 un numero dispari")
        if numero_pari_composto == True: # is_num_primo_verificabile == True and type(check_pari) is int and is_num_primo == False:
            print("-\xc8 un numero composto")
            lista_num_divisibili = lista_divisibile(num)
        else: # numero disparo, primo oppure composto ?
            lista_num_divisibili = lista_divisibile(num)
            if len(lista_num_divisibili) == 2: # Numero primo, definizione: "divisibile solo per 1 o per se stesso.".
                is_num_primo = True
            print("-\xc8 un numero primo: " + str(is_num_primo))
    check_palindromo(num)
    return num

def num_primo_verificabile(num):
    is_num_primo_verificabile = False
    if type(num) is not int or num < 1:
        print("Errore = " + str(num) + " è un numero né primo, né composto")
    elif num in range(1,3): # range int python : 1 e 2
        if num == 1:
            print("Il numero 1 ha un solo divisore, cioé 1. Viene escluso dalla verifica.")
        else:
            print("Il numero 2 è l'unico numero pari ad essere anche numero primo")
    else:
        is_num_primo_verificabile = True
    return is_num_primo_verificabile

def lista_divisibile(num):
    lista_num_divisibili = [num]
    for n in range(num): # es: 33, 55 ## for n =< num_disparo_composto: ## errore in python
        if (n > 0): # num:0 = errore python
            divisibile = num / n
            divisibile = virgola_zero_to_int(divisibile)
            if type(divisibile) is int:
                lista_num_divisibili.append(n)
    print("-\xc8 divisibile per : " + str(lista_num_divisibili))
    return lista_num_divisibili

def check_palindromo(num):
    check = False
    if type(num) is int:
        if str(num) == str(num) [::-1]:
            check = True
    print("Il numero " + str(num) + " è palindromo (esempio \"12321\") ?\n Risultato: " + str(check))

nome = saluta()
while scenario in ("0","1","2","3","4","5"):
    num1 = valore_num1(scenario)
    richiesta = "4"
    num2 = 0
    if scenario in ("0","1","2","3","5"):
        richiesta = valore_richiesta()
        num2 = valore_num2()
    risultato = calcolo(num1, richiesta, num2)
    scenario = valore_scenario()
