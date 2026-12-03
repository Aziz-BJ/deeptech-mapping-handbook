import numpy as np
comps="""grey|5378|2079,1025
grey|30623|570,1052
grey|34513|1271,1183
grey|37297|1611,1267
grey|418|2478,1338
grey|725|372,1378
grey|7926|854,1380
grey|20558|1981,1386
grey|509|2502,1398
grey|1751|473,1523
grey|18104|2054,1589
grey|2423|560,1610
grey|17627|1674,1611
grey|19009|2634,1628
grey|538|1297,1811
grey|9691|1481,1905
grey|517|2035,2000
grey|94|1372,2073
grey|23834|2232,2542
grey|17480|2626,2648
grey|23473|1555,2732
grey|16866|1795,2735
grey|71|2890,2765
grey|408|2064,2913
grey|711|1942,3030
m1|69016|1062,768
m1|6585|509,1447
m1|31889|2398,1532
m1|13288|1387,1649
m1|6840|1347,1896
m1|26184|2227,2126
m1|35836|1569,2358
m1|11477|2020,2614
k100|47511|1592,816
k100|68015|1798,1981
k100|1285|2172,2368
k100|21095|1951,2400
k100|718|2219,2482"""
anch={ 'Egypt':((2004,831),(30.8,26.8)),'Nigeria':((1212,1490),(8.1,9.6)),'Kenya':((2341,1848),(37.9,0.5)),
 'South Africa':((1842,2994),(24.7,-29.0)),'Senegal':((397,1278),(-14.5,14.4)),'Benin':((1000,1486),(2.3,9.3)),
 'Mali':((802,1176),(-2.0,17.6)),'Tunisia':((1314,542),(9.5,34.0)),'CIV':((700,1566),(-5.5,7.5)),'Ghana':((860,1546),(-1.0,7.9)),
 'Togo':((947,1542),(0.8,8.6)),'Uganda':((2127,1815),(32.4,1.3)),'Rwanda':((2035,1950),(29.9,-2.0))}
C={'Algeria':(2.6,28.2),'Angola':(17.5,-12.3),'Benin':(2.3,9.3),'Botswana':(24.7,-22.3),'Burkina Faso':(-1.6,12.3),'Burundi':(29.9,-3.4),
'Cabo Verde':(-23.9,15.1),'Cameroon':(12.7,5.7),'CAR':(20.9,6.6),'Chad':(18.7,15.3),'Comoros':(43.7,-11.9),'Congo':(15.2,-0.8),'DRC':(23.6,-2.9),
'Djibouti':(42.6,11.7),'Egypt':(30.8,26.8),'Equatorial Guinea':(10.3,1.6),'Eritrea':(38.8,15.4),'Eswatini':(31.5,-26.6),'Ethiopia':(39.6,8.6),
'Gabon':(11.6,-0.6),'Gambia':(-15.4,13.4),'Ghana':(-1.0,7.9),'Guinea':(-11.0,10.4),'Guinea-Bissau':(-15.0,12.0),'CIV':(-5.5,7.5),'Kenya':(37.9,0.5),
'Lesotho':(28.2,-29.6),'Liberia':(-9.4,6.4),'Libya':(17.2,27.0),'Madagascar':(46.7,-19.4),'Malawi':(34.3,-13.2),'Mali':(-2.0,17.6),
'Mauritania':(-10.3,20.3),'Mauritius':(57.6,-20.3),'Morocco':(-6.9,31.8),'Mozambique':(35.5,-17.3),'Namibia':(17.2,-22.1),'Niger':(9.4,17.4),
'Nigeria':(8.1,9.6),'Rwanda':(29.9,-2.0),'Sao Tome':(6.6,0.3),'Senegal':(-14.5,14.4),'Seychelles':(55.5,-4.6),'Sierra Leone':(-11.8,8.6),
'Somalia':(45.9,6.1),'South Africa':(24.7,-29.0),'South Sudan':(30.2,7.3),'Sudan':(30.0,15.9),'Tanzania':(34.8,-6.3),'Togo':(0.9,8.5),
'Tunisia':(9.5,34.0),'Uganda':(32.4,1.3),'Zambia':(27.8,-13.5),'Zimbabwe':(29.9,-19.0),'Western Sahara':(-12.9,24.2)}
P=np.array([a[0] for a in anch.values()],float); G=np.array([a[1] for a in anch.values()],float)
A=np.c_[P,np.ones(len(P))]
co,res,_,_=np.linalg.lstsq(A,G,rcond=None)
pred=A@co; err=np.abs(pred-G)
print('fit max error lon,lat:',err.max(0).round(2),' mean:',err.mean(0).round(2))
names=list(C); CG=np.array([C[n] for n in names])
for line in comps.splitlines():
    c,n,xy=line.split('|'); x,y=map(float,xy.split(','))
    lon,lat=np.array([x,y,1])@co
    dist=np.hypot(CG[:,0]-lon,CG[:,1]-lat); o=np.argsort(dist)
    print(f"{c:5s} {n:>6s} ({lon:6.1f},{lat:6.1f}) -> {names[o[0]]} ({dist[o[0]]:.1f}); next {names[o[1]]} ({dist[o[1]]:.1f})")

# inverse: pixel from lon/lat
M=np.array([[co[0,0],co[0,1]],[co[1,0],co[1,1]]]).T  # [lon,lat] = [x,y]@M + b
b=co[2]
inv=np.linalg.inv(np.array([[co[0,0],co[1,0]],[co[0,1],co[1,1]]]))
pts={'Gambia':(-15.4,13.45),'Cabo Verde Santiago':(-23.6,15.1),'Cabo Verde Sal':(-22.9,16.7),'Sao Tome':(6.6,0.25),'Principe':(7.4,1.6),
'Comoros Grande':(43.3,-11.7),'Comoros Anjouan':(44.4,-12.2),'Seychelles Mahe':(55.5,-4.65),'Mauritius':(57.55,-20.25),'Reunion':(55.5,-21.1),'Cabinda':(12.3,-5.0)}
import json
out={}
for k,(lon,lat) in pts.items():
    px=np.array([[co[0,0],co[1,0]],[co[0,1],co[1,1]]])
    x,y=np.linalg.solve(px.T, np.array([lon,lat])-b)
    out[k]=[round(float(x)),round(float(y))]
print(json.dumps(out))
