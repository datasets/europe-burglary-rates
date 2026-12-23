# Fact sheet (excluded from DataHub sync)
Print everything below with one paste, from the dataset folder:

```
python3 - <<'EOF'
import csv
R={(r["country"],int(r["year"])):r for r in csv.DictReader(open("data/rates.csv"))}
h=lambda c,y:float(R[c,y]["home_burglary_rate"])
ch=lambda c,a,b:round(100*(h(c,b)/h(c,a)-1),1)
print("countries",len({c for c,_ in R}),"years",min(y for _,y in R),max(y for _,y in R))
print("Dutch home burglaries",R["Netherlands",2012]["home_burglaries"],R["Netherlands",2024]["home_burglaries"])
for c in ("Netherlands","Denmark"): print(c,h(c,2012),h(c,2024),ch(c,2012,2024))
C=[(float(r["change_since_2012_pct"]),r["country"]) for r in csv.DictReader(open("data/change.csv")) if r["change_since_2012_pct"]]
print("steady series",len(C),"fell",sum(x<0 for x,_ in C),"at least halved",sum(x<=-50 for x,_ in C)); print(sorted(C))
print("Germany",h("Germany",2015),h("Germany",2021),h("Germany",2024),ch("Germany",2015,2021))
P={r["country"]:(r["peak_year"],r["peak_rate"],r["latest_rate"]) for r in csv.DictReader(open("data/change.csv"))}
for c in ("Germany","Switzerland","Austria","Italy"): print(c,"since 2021",ch(c,2021,2024),"peak, latest",P[c])
print("Italy",h("Italy",2008),h("Italy",2012),h("Italy",2024))
print("Lithuania robbery",R["Lithuania",2008]["robbery_rate"],R["Lithuania",2024]["robbery_rate"])
g=[R["Greece",y] for y in (2016,2017)]; print("Greece home, theft",[(r["home_burglary_rate"],r["theft_rate"]) for r in g])
print("Dutch burglary of all kinds",R["Netherlands",2009]["burglary_rate"],R["Netherlands",2010]["burglary_rate"])
print("peak years of the 17",sorted(P[c][0] for _,c in C))
for c in ("England and Wales","Scotland","Hungary","Norway","France"): print(c,"home burglary years",[y for (k,y),r in sorted(R.items()) if k==c and r["home_burglary_rate"]])
print("Austria 2023 to 2024",ch("Austria",2023,2024),"Austria high since 2021",max((h("Austria",y),y) for y in range(2021,2025)),"Croatia since 2008",ch("Croatia",2008,2024),"Italy since 2008",ch("Italy",2008,2024))
n=lambda r,k:int(r[k] or 0)
for a,b in (("home_burglaries","burglaries"),("vehicle_thefts","thefts")): print(a,"above",b,[(k) for k,r in sorted(R.items()) if n(r,b) and n(r,a)>n(r,b)])
print("Estonia all burglary figures",sum(bool(r["burglaries"]) for (k,y),r in R.items() if k=="Estonia"))
B=list(csv.DictReader(open("data/breaks.csv"))); print("breaks listed",len(B),"of the 17, after 2012, home burglary:",[(b["country"],b["first_year"]) for b in B if b["offence"]=="home burglary" and b["first_year"]>"2012" and b["country"] in {c for _,c in C}])
EOF
```

Printed on 23 December 2026:

```
countries 41 years 2008 2024
Dutch home burglaries 85810 20995
Netherlands 512.9 117.01 -77.2
Denmark 1038.02 370.93 -64.3
steady series 17 fell 17 at least halved 10
[(-82.3, 'Estonia'), (-79.6, 'Lithuania'), (-77.2, 'Netherlands'), (-73.7, 'Slovakia'), (-69.0, 'Portugal'), (-64.3, 'Denmark'), (-62.5, 'Malta'), (-62.2, 'Austria'), (-57.1, 'Croatia'), (-54.3, 'Belgium'), (-47.6, 'Germany'), (-38.2, 'Spain'), (-36.4, 'Finland'), (-34.0, 'Italy'), (-31.6, 'Switzerland'), (-29.9, 'Iceland'), (-23.3, 'Sweden')]
Germany 205.84 65.22 93.98 -68.3
Germany since 2021 44.1 peak, latest ('2015', '205.84', '93.98')
Switzerland since 2021 46.3 peak, latest ('2013', '493.49', '307.69')
Austria since 2021 36.1 peak, latest ('2009', '236.57', '69.57')
Italy since 2021 25.3 peak, latest ('2013', '421.25', '263.84')
Italy 257.04 399.63 263.84
Lithuania robbery 107.45 11.64
Greece home, theft [('217.18', '530.04'), ('91.88', '860.55')]
Dutch burglary of all kinds 1721.39 744.22
peak years of the 17 ['2008', '2008', '2008', '2009', '2009', '2009', '2010', '2011', '2011', '2012', '2012', '2012', '2013', '2013', '2013', '2013', '2015']
England and Wales home burglary years [2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018]
Scotland home burglary years [2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018]
Hungary home burglary years [2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015]
Norway home burglary years [2008, 2009, 2010, 2011, 2012, 2013, 2014]
France home burglary years [2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2020, 2021, 2022, 2023, 2024]
Austria 2023 to 2024 -16.5 Austria high since 2021 (83.3, 2023) Croatia since 2008 -9.8 Italy since 2008 2.6
home_burglaries above burglaries [('Albania', 2008), ('Albania', 2009), ('Albania', 2010), ('Albania', 2011), ('Albania', 2012), ('Albania', 2013), ('Albania', 2014), ('Albania', 2015), ('Albania', 2016), ('Bulgaria', 2022), ('Bulgaria', 2023), ('Bulgaria', 2024), ('Luxembourg', 2015), ('Luxembourg', 2016)]
vehicle_thefts above thefts [('Cyprus', 2010), ('Cyprus', 2011), ('Cyprus', 2012), ('Cyprus', 2013), ('Cyprus', 2014), ('Cyprus', 2015), ('Cyprus', 2016), ('Cyprus', 2017)]
Estonia all burglary figures 0
breaks listed 103 of the 17, after 2012, home burglary: []
```

Checked against national sources on 23 December 2026: Statistics Netherlands table 83651NED counts 92,075 thefts and burglaries from homes in 2012 and 22,415 in 2024 (down 76%); Statistics Denmark table STRAF11 counts 43,266 residential burglaries plus 15,289 in uninhabited buildings in 2012, and 14,405 plus 7,975 in 2024, close to Eurostat's 57,927 and 22,112.
