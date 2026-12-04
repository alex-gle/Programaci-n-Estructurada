 
import numpy as np 
sistolica = np.array( 
 [118, 135, 142, 110, 128, 155, 121] 
) 
#a) Calcula el promedio y la desviacion estandar 
promedio = np.mean(sistolica) 
desv_est = np.std(sistolica) 
print("promedio:", promedio) 
print("desviacion estadar:", desv_est) 
#b) Cuebnta cuantas lescturas son >= 130 mmHg 
mayores_130 = sistolica >= 130 
cantidad = np.sum(mayores_130) 
print("Lecturas >= 130:", cantidad) 
#c) Indica en que posiciones estam estas lecturas 
posiciones = np.flatnonzero(sistolica >= 130) 
print("posiciones:", posiciones) 
