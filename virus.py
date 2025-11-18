import random

#Starting population
virus_poly = 22
virus_trojan = 27
virus_zuko = 13

'''Three types of traits: (3) Last longer, (1) remain undetected,
     (2) can tolarate up to 47 degrees celsius.'''
    
total_virus = virus_poly + virus_trojan + virus_zuko 
for virus in range(total_virus):
        
    trait_type = random.randint(1,3)
    
    if trait_type == 3:
        virus_poly += 6
    elif trait_type == 1:
        virus_trojan += 6
    else:
        virus_zuko += 6

'''The virus has has been obsevered for the past 7 days 
    to see how fast it spreads'''
for day in range(1,8):
    
    print(f'Day: {day}')
    
    print(f'Only {virus_poly} poly viruses survived today.')
    print(f'Only {virus_trojan} trojan viruses survived today.')
    print(f'Only {virus_zuko} zuko viruses survived today.')
    
    #Total number of viruses after a single day
    total_virus = virus_poly + virus_trojan + virus_zuko
    print(f'The total number of viruses: {total_virus}')
    print()
    
    #After 3 days the virus dies leaving its offspring
    if day % 3 == 0:
        print("Old viruses die out")
        baby_poly = virus_poly - 12
        baby_trojan = virus_trojan - 12
        baby_zuko = virus_zuko -12
        
        virus_poly = baby_poly
        virus_trojan = baby_trojan
        virus_zuko = baby_zuko

    
    
