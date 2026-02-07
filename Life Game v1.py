import sys
import random
import time

i = 0
while i == 0:
    name = input("Firstname?")
    name2 = input("Middlename?")
    name3 = input("Lastname?")
    print("your name is",name,name2,name3)
    gender = input("Male or Female?")
    break

modern = (random.randint(1990, 2029)) #3
future = (random.randint(2030, 2199)) #2
farfuture = (random.randint(2200, 3000)) #1
twentyeth = (random.randint(1914, 1995)) #4
industrial = (random.randint(1834, 1913)) #5
american = (random.randint(1736, 1835)) #6
columbian = (random.randint(1398, 1799)) #7
precolumbian = (random.randint(891, 1397)) #8
medival = (random.randint(123, 1425)) #9
roman = (random.randint((-650), 275)) #10
tribal = (random.randint((-3300), -600)) #11
prehistoric = (random.randint((-2000000), (-3299))) #12
rift = (random.randint((-358000000), (-299999999))) #99

while i == 0:
    era = input("Give us an era 1 to 12, the lower the number the more futuristic")
    if era == "1":
        print("you were born in",farfuture)
        year = farfuture
    if era == "2":
        print("you were born in", future)
        year = future
    if era == "3":
        print("you were born in", modern)
        year = modern
    if era == "4":
        print("you were born in", twentyeth)
        year = twentyeth
    if era == "5":
        print("you were born in", industrial)
        year = industrial
    if era == "6":
        print("you were born in", american)
        year = american
    if era == "7":
        print("you were born in", columbian)
        year = columbian
    if era == "8":
        print("you were born in", precolumbian)
        year = precolumbian
    if era == "9":
        print("you were born in", medival)
        year = medival
    if era == "10":
        print("you were born in", roman)
        year = roman
    if era == "11":
        print("you were born in", tribal)
        year = tribal
    if era == "12":
        print("you were born in", prehistoric)
        year = prehistoric
    break
namepreset = 1
while i == 0:
    godmode = input("godmode settings, Y/N?")
    if godmode == "y":
        year = input("Year")
        momlast = input("mom's last name")
        print("country:Coming soon!")
        print("city:Coming soon!")
        print("talents:Coming soon!")
        namepreset = 0
    break
possibilites_disease1 = ['Covid-19','Covid-36','Pnumonea','Cowpox','Flu','Spanish Flu','Anxiety','Cancer','Asthma','Common Cold','Frozen Virus','Mad Cow Disease','Nordic Plague','Stomach Bug','Monkeypox','Gout','Chlymidia','Malaria','Rabies','Tuberculosis','Anal Infection']
namelist_farfuturemale = ['Jorje', 'Tome', 'Xyte-1', 'Xyte-2', 'Xyte-3', 'Lexic', 'Tum','Janje','Xyle','Daves','NyK','T1mothy','X','Y','W','C','Gamma','Zeta','Yylde','LeonRdo','Kale','Alpha','Beta','Sigma','Epsilon','Jeff-Incarnation','Tedyfyr','Jayxe','Xyx','Christian','Timothy','Gerry','Turtise','Klays','Jehke','Tiner','Gergoyr','Tedorge','P-75','P-23','P-35']
namelist_farfuturefemin = ['Chelsea','Nyx','Tinae','Hessixa','Tyna','W','Z','Zyliah','Ginera','Lisa','A','S','ZiC','AVa','Ava','ELyca','Alley','Garneta','Omina','Ifynte','Ilisa','Kegory','Gordan','Slintery','Bud','Wheck','P-82','P-99','P-156','Tile','Ligina','Peach','Princess','Prine','Pringle','Viana','Woder',"Samtah",'Tyrefloges','Al-Moma','Mia-Mama']
lnamelist = ['Dave','Musk','Trum','Joseph','Kryne','Xyll','Mantooth','Smith','Duzbabkova','Murphy','Welsh','Kelly','Ivanov','Kuvnetsov','Popov','Jones','William','Brown','Taylor','Swift','Martin','Bernard','Roberts','Miller','Schmidt','Schneider','Nowak','Kowalski','Kowalcyzk','Russo','Mussolini','Himmler','Hitler','Ferrari','Putin','Rasputin','Russo','Alberto','Lopez','Gomez','Martinez','Hernandez','Gonzalez','Perez','Romerez','Guadeloupe','Kaya','Yilmez','Demir','Celik','Nguyen','Zhang','Kim','Lee','Parks','Liu','Lee','Chen','Stuart-Houston','Stuart','Alfonso','Nixon','Clinton','Frederick','Darder','Heffely','Gustafson','Jenson','Garnet','Mason','Matt','Garrelts','Poppens','Sue','Armstrong','Aldrin','Hilton','Milton','Ferdinand','Jarl','Brozovsky','Gergov','Chamberlin','Arvizu','Benedict','Madison','van Buren','Milhouse','Ryans']
namelist_futuremale = ['Gary','Houston','Abraham','Caleb','Celeb','Abdallah','Mohammed','Jesus','Christian','Arnuld','Arnold','Arthur','Agar','Adolf','Adolph','Adolphus','Abe','Alma','Alexander','Gregory','Timothy','Baron','Mat','Eli','Andes','Angel','Craig','Craigory','Greg','Bob','Tom','Tim','Todd','Rodd','Bart','Dancer','Rudolf','Klaus','Jess','Janet','Jessie','Gilbert','Franklin','Frank','John','Johnson','Andrew','Ainstein','Albert','Alberto','James','Jamie','Jack','Jackson','Will','William','Joeseph','Lee','Parker','Connor','Clark','Craigg','Gunner','Bud','Buddy','Bal']
namelist_futurefemin = ['Chelesea','Ava','Anna','Annie','Ruth','Leslie','Linda','Rhyana','Daniela','Maddy','Alicia','Olivia','Reggie','Rudolph','Jess','Jessie','Janice','Diya','Giana','Dani','Chana','Dany','Lisa','Landalf','Madrid','Dorothy','Ganterlacks','Gorseoth']
if era == "1":
  #  grandparentage = random.randint((year-150),(year-50))
  #  parentage = random.randint((year-65),(year-20))
    dadfirstname = random.choice(namelist_farfuturemale)
    dadmiddlename = random.choice(namelist_farfuturemale)
    if godmode == "y":
        momfirst = random.choice(namelist_farfuturefemin)
        mommid = random.choice(namelist_farfuturefemin)
    else:
        momfirst = random.choice(namelist_farfuturefemin)
        mommid = random.choice(namelist_farfuturefemin)
        momlast = random.choice(namelist_farfuturefemin)
    print("=====", year, "=====")
    print("I am", name, name2, name3)
    print("I was born in", year)
    print("My gender is", gender)
    print("My Father is", dadfirstname, dadmiddlename, name3)
    if godmode == "y":
        print("My Mother is", momfirst, mommid, momlast)
    else:
        print("My Mother is", momfirst, mommid, random.choice(lnamelist))
    print("My paternal grandfather is", random.choice(namelist_futuremale), random.choice(namelist_futuremale), name3)
    print("My paternal grandmother is", random.choice(namelist_futurefemin), random.choice(namelist_futurefemin),
          random.choice(lnamelist))
    if godmode == "y":
        print("My maternal grandfather is", random.choice(namelist_futuremale), random.choice(namelist_futuremale),
              momlast)
    else:
        print("My maternal grandfather is", random.choice(namelist_futuremale), random.choice(namelist_futuremale),
              momlast)
        print("My maternal grandmother is", random.choice(namelist_futurefemin), random.choice(namelist_futurefemin),
              random.choice(lnamelist))
    print("My father is",((year)-random.randint((year-65),(year-20))))
    print("My mother is",((year)-random.randint((year-65),(year-20))))
    print("My paternal grandfather is",((year)-random.randint((year - 150), (year - 50))))
    print("My paternal grandmother is", ((year) - random.randint((year - 150), (year - 50))))
    print("My maternal grandfather is", ((year) - random.randint((year - 150), (year - 50))))
    print("My maternal grandmother is", ((year) - random.randint((year - 150), (year - 50))))
    print("Type k to die")
    print("d to do something.")
    intellect = 10
    happyness = 150
    diseases = 0
    age = 0
    health = 200
    wealth = 0.00
    jobs = 0
    paycheck = 0
    disease = 0
    karma = 0
    car = 0
    lawyer = 0
    while i == 0:
        thing = input("Type a to age up")
        if thing == "a":
            year = year + 1
            fun = 0
            if health < 0:
                sys.exit("You died of sumptin")
            age = age + 1
            if age == 6 or age == 5:
                grade = 'kindergarten'
            if age == 7:
                grade = 1
            if age == 8:
                grade = 2
            if age == 9:
                grade = 3
            if age == 10:
                grade = 4
            if age == 11:
                grade = 5
            if age == 12:
                grade = 6
            if age == 13:
                grade = 7
            if age == 14:
                grade = 8
            if age == 15:
                grade = 9
            if age == 16:
                grade = 10
            if age == 17:
                grade = 11
            if age == 18:
                grade = 12
            if age == 19:
                grade = 13
            print("=====", year, "=====")
            print("=====", age, "=====")
            print("Health is",health)
            print("Mental State is",happyness)
            print("Money is",wealth)
            print("Your paycheck is",paycheck)
            print("Your smarts are",intellect)
            if karma > 25:
                print("Your actions came back to you, eh?")
                time.sleep(5.55555555555555555555555555555555)
                print("Kirk & McConkie (1) $175.75, %76 success rate")
                print("Morgan & Morgan (2) $115.25, %49 success rate")
                print("Public Defender (3) $0, %??? success rate")
                knmc = random.randint(1,100)
                mnm = random.randint(1,100)
                pbld = random.randint(1,100)
                pbldr = random.randint(1,100)
                lawyer = input("Choose a lawyer")
                if lawyer == "1":
                    if wealth > 175.74:
                        print("lawyer get!")
                        wealth = wealth - 175.75
                        if knmc < 77:
                            plea = input("How do you plea, 1 for guilty, 2 for not?")
                            if plea == 1:
                                print("you aren't")
                                karma = karma - 25
                            elif plea == 2:
                                print("you are free")
                                karma = karma - 25
                        else:
                            plea = input("How do you plea, 1 for guilty, 2 for not?")
                            if plea == 1:
                                print("GUILTY!")
                                sentence = 15
                                karma = karma - 5
                            elif plea == 2:
                                print("GUILTY!")
                                sentence = 25
                                karma = karma - 1
                    else:
                            print("No money")
                elif lawyer == "2":
                    if wealth > 115.24:
                        print("lawyer get!")
                        wealth = wealth - 115.25
                        if mnm < 50:
                            plea = input("How do you plea, 1 for guilty, 2 for not?")
                            if plea == 1:
                                print("you aren't")
                                karma = karma - 25
                            elif plea == 2:
                                print("you are free")
                                karma = karma - 25
                        else:
                            plea = input("How do you plea, 1 for guilty, 2 for not?")
                            if plea == 1:
                                print("GUILTY!")
                                sentence = 15
                                karma = karma - 5
                                break
                            elif plea == 2:
                                print("GUILTY!")
                                sentence = 25
                                karma = karma - 1
                                break
                    else:
                        print("No money")
                else:
                    print("You aren't cooperating, jail for you!")
                    sentence = 30
                    karma = karma - 10
            elif lawyer == "3":
                print("lawyer get!")
                if pbld < (pbldr + 1):
                    plea = input("How do you plea, 1 for guilty, 2 for not?")
                    if plea == 1:
                        print("you aren't")
                        karma = karma - 25
                        break
                    elif plea == 2:
                        print("you are free")
                        karma = karma - 25
                        break
                else:
                    plea = input("How do you plea, 1 for guilty, 2 for not?")
                    if plea == 1:
                        print("GUILTY!")
                        sentence = 15
                        karma = karma - 5
                        break
                    elif plea == 2:
                        print("GUILTY!")
                        sentence = 25
                        karma = karma - 1
                        break
            if age == 5:
                print("You are now enrolled in Primary/Elementary School")
                happyness = happyness - 5
                intellect = intellect + 10
            elif age > 5 and age < 13:
                print("You are Grade",grade)
                intellect = intellect + 5
            if age == 13:
                print("You are now enrolled in Middle School")
                intellect = intellect + 15
                happyness = happyness - 10
            elif age > 13 and age < 16:
                print("You are Grade",grade)
                intellect = intellect + 5
            if age == 16:
                starter = 1
                print("You are now enrolled in Secondary/High School")
                intellect = intellect + 10
                happyness = happyness - 20
            elif age > 16 and age < 20:
                print("You are Grade",grade)
                intellect = intellect + 5
            if age == 19:
                print("You have graduated!!")
                happyness = happyness + 75
                intellect = intellect + 10
            if happyness < 100:
                print("You are Depressed")
            if happyness < 50:
                print("You must increase your happiness or you will die.")
            if happyness < 1:
                sys.exit("You killed yourself because of your mental state.")
            if jobs == 1:
                wealth = wealth + 7.75
                paycheck = 7.75
            elif jobs == 2:
                wealth = wealth + 15.50
                happyness = happyness - 2
                paycheck = 15.50
            elif jobs == 3:
                wealth = wealth + 30.65
                happyness = happyness - 5
                paycheck = 30.65
            elif jobs == 4:
                wealth = wealth + 65.35
                happyness = happyness - 10
                paycheck = 65.35
            if diseases != 0:
                health = health - 3
                print("Your disease(s) are/is still active")
            if age > 10:
                disease = disease + random.randint(1,25)
                if disease > 50:
                    diseases = random.choice(possibilites_disease1)
                    print("You have",diseases)
                    health = health - 15
                    disease = 0
        elif thing == "k":
            sys.exit("You commited suicide")
        elif thing == "d":
            print("Doctor = 1")
            print("Play = 2")
            print("Gamble = 3")
            print("Work = 4")
            print("Retire = 5")
            print("Health = 6")
            print("Crime = 7")
            print("Date = 8")
            # 6 = health for people 15 or older
            # 7 = crime for people 14 or older
            # 8 = date for people 17 or older
        elif thing == "1":
            if diseases != 0:
                if wealth > 5.75:
                    diseases = 0
                    wealth = wealth - 5.75
                    print("You no longer have your disease(s)")
                else:
                    print("you need $5.75 to use the doctor.")
            else:
                print("No diseases today!")
        elif thing == "2":
            fun = 0
            if fun < 3:
                print("Have fun")
                happyness = happyness + 15
                fun = fun + 1
            else:
                print("You can't get a break can you?")
        elif thing == "3":
            if age > 17:
                bet = input("How much do you bet?")
                if bet > wealth:
                    print("You do NOT have enough money for that.")
                else:
                    while i == 0:
                        yougamble = random.randint(3,19)
                        theygamble = random.randint(3,19)
                        nextcard = random.randint(1,12)
                        print("Your value is",yougamble)
                        print("Their value is",theygamble)
                        choicegamble = input("Type 'D' if you want to draw a card, and anything else if not.")
                        if choicegamble == "D":
                            yougamble = yougamble + nextcard
                            if yougamble > 20:
                                print("Bust!")
                                wealth = wealth - bet
                                break
                            elif yougamble < 20:
                                print("Your value is",yougamble)
                            elif yougamble == 20:
                                print("WIN!!!")
                                wealth = wealth + bet
                                break
                        else:
                            nextcard = random.randint(1,12)
                            theygamble = theygamble + nextcard
                            if theygamble > 20:
                                print("They busted, you win!!")
                                wealth = wealth + bet
                                break
                            elif theygamble < 20:
                                print("Their value is",theygamble)
                            elif theygamble == 20:
                                print("You lose!")
                                wealth = wealth - bet
                                break
            else:
                print("Too young, must be 18+ to gamble.")
        elif thing == "4":
            if age > 14:
                listcool = ['Newspaper Editor','Writor','Fast Food Cook','Retail Worker','Tax Collector','Janitor','Substitute Principal','Phone Operator','Buffet Cook','Vacuum Salesman','Burger Inspector','Garbage Man','Hot Dog Seller']
                job_options = [random.choice(listcool),random.choice(listcool),random.choice(listcool),random.choice(listcool)]
                print(job_options)
                job = input("What job do you want?")
                if jobs < 4:
                        print("You got da job!")
                        jobs = jobs+ 1
                else:
                    print("too much work, must rest")
                    health = health - 5
            else:
                print("Too young, try at 15")
        elif thing == "5":
            if jobs > 0:
                print("Job Quitted.")
                jobs = jobs - 1
            else:
                print("You are already unemployed")
        elif thing == "6":
            if wealth < 17.75:
                print("You need $17.75 for health")
            else:
                wealth = health - 17.75
                print("You will get phyisotherapy soon")
                time.sleep(10.5)
                print("You have gotten physiotherapy")
                health = health + 15
        elif thing == "7":
            if age < 14:
                print("You are too young")
                karma = karma + 1
            else:
                print("Murder 7")
                print("Scamming 6")
                print("Robbery 5")
                print("Burglary 4")
                print("GTA 3")
                print("Protesting 2")
                print("'What was i thinking?' 1")
                crime = input("What crime are you willing to commit?")
                crimelist = ['boxer','bomber','cashier','lone woman','husband','hunter','sleeper','binge watcher','bus driver','janitor','glutton','beer manufacter','health inspector','advertiser','actor','policeman','engineer','tatter-tot cooker','riot police']
                if crime == "7":
                    print("You killed a",random.choice(crimelist))
                    karma = karma + 7
                elif crime == "6":
                    print("You scammed a",random.choice(crimelist))
                    karma = karma + 3
                    wealth = wealth + random.randint(9.75,50.50)
                elif crime == "5":
                    print("You robbed a",random.choice(crimelist))
                    karma = karma + 6
                    wealth = wealth + random.randint(0.75,135.95)
                elif crime == "4":
                    print("You burgled",random.choice(crimelist))
                    karma = karma + 5
                    wealth = wealth + random.randint(9.75,350.95)
                elif crime == "3":
                    if age > 15:
                        print("You stole a",random.choices(crimelist),"'s car")
                        karma = karma +5
                        car = car + 1
                    else:
                        print("You dont have a liscence")
                elif crime == "2":
                    print("You protested the government")
                elif crime == "1":
                    print("You came to your senses")
                else:
                    print("You don't know what you're saying...")
        elif thing == "8":
            if age > 16:
                print(random.choice(namelist_futuremen),random.choice(namelist_futuremen),random.choice(lnamelist))
                print("Age is",(age + random.randint(-2,5))),print('1')
                print(random.choice(namelist_futuremen),random.choice(namelist_futuremen),random.choice(lnamelist))
                print("Age is",(age + random.randint(-2,5))),print('2')
                print(random.choice(namelist_futuremen),random.choice(namelist_futuremen),random.choice(lnamelist))
                print("Age is",(age + random.randint(-2,5))),print('3')
                print(random.choice(namelist_futurefemin),random.choice(namelist_futurefemin),random.choice(lnamelist))
                print("Age is",(age + random.randint(-2,5))),print('4')
                print(random.choice(namelist_futurefemin),random.choice(namelist_futurefemin),random.choice(lnamelist))
                print("Age is",(age + random.randint(-2,5))),print('5')
                print(random.choice(namelist_futurefemin),random.choice(namelist_futurefemin),random.choice(lnamelist))
                print("Age is",(age + random.randint(-2,5))),print('6')
                gf = input('Choose one')
            else:
                print("You are too young for this")