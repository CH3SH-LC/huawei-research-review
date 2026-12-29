from pathlib import Path
import csv,json
from decimal import Decimal as D
from statistics import mean

def fixed_weights(coeff, rows, expected):
    """Apply the same linear combination to scores and reported means.
    With common nonnegative normalized weights, the weighted residual
    must be zero up to rounding. Scores here are integer hundredths.
    """
    residual = [sum(k*(r[j]-r[-1]) for k,r in zip(coeff, rows))
                for j in range(len(rows[0])-1)]
    bound = sum(map(abs,coeff))
    print('weighted residuals (hundredths)',residual,'rounding bound',bound)
    return residual==expected and min(residual)>bound

def cogni():
    return fixed_weights([5,-3,-2],[
        [6267,8617,4173,3609,5466], # w/o Dynamic
        [7150,9172,4014,3333,5929], # Full
        [4167,7500,3504,3272,4611], # w/o Dense GRPO
    ],[1230,248,1494,1181])

def vision():
    return fixed_weights([3,1,-1,-2],[
        [455,432,372,483,441,452,492,405,472,435], # VisionDirector
        [461,433,290,435,366,457,493,396,489,420], # GPT Image 1 [High]
        [425,415,235,456,357,426,457,368,463,400], # FLUX.1 Kontext [Pro]
        [438,416,343,466,414,438,481,382,469,427], # Qwen-Image-Edit
    ],[54,11,14,25,33,40,79,8,33])

def check_hats():
    path=Path(__file__).parent/'worksheets'/'C042.csv'
    total=bad=0
    dy,dd=D('0.005'),D('0.05')
    with path.open(encoding='utf-8-sig',newline='') as f:
        for r in csv.DictReader(f):
            total+=1
            x,y,v=map(D,(r['baseline'],r['HATS'],r['printed_pct']))
            lo=100*(max(0,x-dy)/(y+dy)-1)
            hi=100*((x+dy)/(y-dy)-1)
            if lo>v+dd or hi<v-dd:
                bad+=1
                print('C042',r['table'],r['backbone'],r['method'],r['column'],
                      'printed',v,'range',round(lo,5),round(hi,5))
    return total,bad

def require(value, paper):
    if not value:
        raise ValueError('Recheck inputs for '+paper)

def C002():
    require(len(range(1,6)) == 5,'C002')

def C003():
    require(round(sum([97.6,93.2,88.8,85.7,78.1])/100,4)==4.434 and 4.434+.0025<4.445 and round(sum([93.8,85,76.7,68.1,59.9])/100,4)==3.835,'C003')
    require(mean([31,46,35,48,4,37,45,58])==38 and mean([31,46,35,48,4,37,45,58,26,31,32,41,7,16,13,11])==30.0625,'C003')

def C005():
    require(55+35+15==105 and set(range(56,91)) & set(range(86,101))==set(range(86,91)),'C005')

def C007():
    require(250*1000/250==1000 and max(250,350)<600,'C007')

def C009():
    require(round(62.31/35.75,3)==1.743 and round(62.31/25.21,3)==2.472 and round(100*(1-25.21/62.31),2)==59.54,'C009')

def C010():
    require(min([50.2,47.4,61.9,47.4])>46.9 and round(67.3-mean([66.3,53.2,76.2,70.5]),3)==.75,'C010')

def C011():
    require(round(mean([8,11.7,8.1]),1)==9.3 and max([8,11.7,8.1])<15.9,'C011')

def C016():
    require([round(mean(x),4) for x in [[.95,.52,.49,.82,.11,.28],[.95,.60,.41,.81,.16,.24],[.97,.58,.26,.80,.19,.14],[.99,.94,.78,.91,.83,.76]]]==[.5283,.5283,.49,.8683],'C016')

def C019():
    require(round(mean([86.47,81.45,94.19,91.33,93.44,64.03,63.91,77.68,96.51,96.67,77.05,74.10])-mean([45.11,65.05,75.58,66,59.02,53.24,33.83,61.83,91.86,88,57.38,66.19]),2)==19.48,'C019')
    require(round(mean([93.98,61.02,88.37,86.67,85.25,64.03,69.17,32.25,39.53,83.33,55.74,46.04,94.73,69.89,86.04,90.67,90.16,62.59])-mean([67.66,42.4,76.16,60.66,45.9,62.58,56.39,25,41.86,62,50,34.53,75.18,37.9,64.53,66.67,54.92,44.6]),2)==18.36,'C019')

def C020():
    require([round(y-x,3) for x,y in ((.481,.533),(.533,.578),(.597,.612),(.612,.624))]==[.052,.045,.015,.012] and round(1-.578,3)==.422,'C020')

def C021():
    require([d for d in [round(x-y,2) for x,y in zip([45.71,36.48,60.38,65.15,7.03,9.13,12.78,8.46,20,36.29,61.11,73.18,6.55,8.72,4.60,10.68],[22.03,36.48,60.38,65.15,7.03,9.13,14.78,15.12,20,36.29,61.11,73.18,6.55,8.72,4.60,10.68])] if d]==[23.68,-2,-6.66],'C021')
    require(sum([4890,4022,4680,4910,5012,4268,4537,4778])/800==46.37125 and sum([1143,1512,1225,1278,1394,1735,1113,846])/800==12.8075 and round(46.37125/12.8075,2)==3.62,'C021')

def C022():
    require(all(x<y for x,y in zip([.542,.382,.557,.499],[.543,.383,.569,.513])) and all(x>y for x,y in zip([.762,.601,.595,.622],[.744,.405,.578,.608])) and .419>.405 and 52.37>51.07,'C022')

def C024():
    require(round(.290-.275,3)==.015 and round(.290-.282,3)==.008,'C024')

def C027():
    require(round(mean([62.67,86.17,41.73,36.09]),3)==56.665 and round(mean([71.33,88.37,35.03,27.55]),3)==55.57 and 56.665>55.57 and 54.66<55.48,'C027')
    require(cogni(),'C027')

def C029():
    require(round(min(148.21,154.88)-82.40,2)==65.81 and round(145.06-82.40,2)==62.66,'C029')

def C032():
    require(round(54.5-41.8,1)==12.7 and round(52.8-41.8,1)==11,'C032')

def C033():
    require(round(mean([50.2,62.8,30.7]),1)==47.9 and round(mean([47.9,65.2,44.3]),1)==52.5 and round(mean([41.3,65.2,44.3]),2)==50.27 and 75.2>74.6,'C033')

def C034():
    require(round(100*(.7213/max(.6053,.6084,.5988)-1),2)==18.56 and 100*(.72135/.60835-1)<18.59,'C034')

def C036():
    require(round(59.94-56.13,1)==3.8 and 59.945-56.125<3.85,'C036')

def C037():
    require(round(23.51-22.03,2)==1.48 and round(23.20-22.03,2)==1.17 and 23.515-22.025<1.5 and round(27.49-25.86,2)==1.63,'C037')

def C038():
    require(round(.508-max(.469,.459,.437),3)==.039 and .39/.039==10,'C038')

def C039():
    require(.136<2.110 and 8.837<54.97,'C039')
    require(min(1.889,2.132,2.328,2.110,.136)==.136,'C039')

def C040():
    require((18035+11217)/2000==14.626 and round(mean([4.55,4.32,3.72,4.83,4.41,4.52,4.92,4.05,4.72]),3)==4.449,'C040')
    require(vision(),'C040')

def C041():
    require([round(100*(v/70.1-1),2) for v in (86,86.2)]==[22.68,22.97],'C041')

def C042():
    require(round(100*(7.50/20.19-1),2)==-62.85 and round(100*(7.50/22.73-1),1)==-67.0,'C042')
    require(check_hats()==(108,11),'C042')

def C044():
    require([round(44.82/x,2) for x in (27.28,31.08)]==[1.64,1.44] and 1.66>1.44,'C044')
    require([round(x,1) for x in (2.10,1.69,1.44)]==[2.1,1.7,1.4] and [round(x,1) for x in (2.12,2.02)]==[2.1,2.0] and 2.66>2.12>2.10>2.02 and round(2.10-1.69,2)==0.41,'C044')

def C045():
    require(5600*5.8==32480 and 33000/5600>5,'C045')

def C052():
    require(round(35.9-26.6,1)==9.3 and round(9.3-7.2,1)==2.1,'C052')

def C055():
    require(round(30.56-19.30,2)==11.26 and 18.40<18.74<18.99<19.30 and 29.83<30.05<30.23<30.56,'C055')

def C058():
    require(70.86<min(86.38,85.61,87.16) and 84.84<min(87.9,87.1,86.27),'C058')
    require(round(mean([89,88,86.90])-mean([86.38,85.61,87.16]),2)==1.58 and round(mean([90.10,88.67,87.70])-mean([87.90,87.10,86.27]),2)==1.73,'C058')

def C059():
    require(round(77.25-75.53,2)==1.72 and 86.15>83.08,'C059')

def C060():
    require([sum(a>b for a,b in zip([4.91,4.925,4.781,4.733,4.75,4.545,3.913,4.776],[4.81,4.85,4.781,4.696,4.549,4.165,3.54,4.875])),round(4.875-4.776,3)]==[6,.099],'C060')

def C061():
    require(round(.573-.567,3)==.006,'C061')

def C062():
    require([round(38.03-x,2) for x in [30.19,27.19]]==[7.84,10.84],'C062')

def C063():
    require(round(mean([65.9,64.2,80.8,77.4,75.2])-mean([59.2,55.8,79.2,72.3,70.9]),2)==5.22,'C063')
    require(round(mean([90.9,93.6,87.1,90.8,89.9,89.2])-mean([90.6,93.7,86.7,90.9,88.5,88.4]),2)==.45,'C063')

def C064():
    require([round(t-.72,2) for t in (.70,.78)]==[-.02,.06],'C064')

def C065():
    require(round(94.3476-92.3368,4)==2.0108 and .8736<.8768 and 10.4010<11.8124 and .0804<.0809,'C065')

def C070():
    require(sum([122,76,106,109,111,109,82,76,88])-874==5 and 83.43>81.34>79.78,'C070')

def C071():
    require([round(x/247153,2) for x in [496087,398212,5550940]]==[2.01,1.61,22.46],'C071')

def C073():
    require(sum(x>y for x,y in zip([49.7,44.1,75.8,66.9,63.2,72.1,89.1,83.8],[48.3,44.5,77.1,69.8,60.4,71.8,85.7,81.6]))==5,'C073')

CHECKS = {'C002':C002, 'C003':C003, 'C005':C005, 'C007':C007, 'C009':C009, 'C010':C010, 'C011':C011, 'C016':C016, 'C019':C019, 'C020':C020, 'C021':C021, 'C022':C022, 'C024':C024, 'C027':C027, 'C029':C029, 'C032':C032, 'C033':C033, 'C034':C034, 'C036':C036, 'C037':C037, 'C038':C038, 'C039':C039, 'C040':C040, 'C041':C041, 'C042':C042, 'C044':C044, 'C045':C045, 'C052':C052, 'C055':C055, 'C058':C058, 'C059':C059, 'C060':C060, 'C061':C061, 'C062':C062, 'C063':C063, 'C064':C064, 'C065':C065, 'C070':C070, 'C071':C071, 'C073':C073}

if __name__ == '__main__':
    import sys
    for key in sys.argv[1:] or CHECKS:
        CHECKS[key]()
        print('PASS',key)
