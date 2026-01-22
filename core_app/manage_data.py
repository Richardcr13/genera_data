
import pandas as pd
import numpy as np
import random

class manage_data:

    def __init__(self):
        pass

    def genrate_data(self):
        ## Generacion de datos sinteticos
        n_filas = 1000000
        data = {
            'id': range(1,n_filas + 1),
            'fecha': pd.date_range(start='2026-01-01',periods=n_filas,freq='s'),
            'nombre': [f"Usuario_{i}" for i in range(0,n_filas)],
            'edad': np.random.randint(18,65,size=n_filas),
            'ingresos' : np.random.normal(3000,500,size=n_filas).round(2),
            'ciudad': random.choices(['CDMX','Veracruz','Puebla','Oaxaca','Estado de Mexico','Guerrero','Peubla'],k=n_filas)
        }
        

        df = pd.DataFrame(data)
        
        for col in ['edad','ingresos','ciudad']:
            df.loc[df.sample(frac=0.1,random_state = 42).index,col]  =np.nan
        
        ##creación de datos duplicados
        #print(df[df.edad.isna()])
        duplicados = df.sample(frac=.8)
        #print(duplicados)
        df = pd.concat([df,duplicados],ignore_index = True)
        #print(df)
        print(df.shape)
        #Inyección de nombre veracruz con mayúsculas y minusculas
        df.loc[df.sample(frac=0.05).index, 'ciudad'] = 'VeRacRuz'

        print(df[df['ciudad'] == 'VeRacRuz'])
        print(df.shape)

        #cambio de edad en una muestra de 7 registros a 250 años (edad extrema) y cambio en los ingresos a valores extremos
        df.loc[df.sample(n=7).index,'edad'] = 250
        df.loc[df.sample(frac=0.04).index,'ingresos'] = -9999

        #definicion de formato de fecha en el dataset y cambio de fecha en 3 registros al azar
        df['fecha'] = df['fecha'].dt.strftime('%Y-%m-%d')
        #print(df.fecha)
        indices_fecha = df.sample(n=3).index
        #print(indices_fecha)
        df.loc[indices_fecha,'fecha'] = '01/01/2026'
        print(df)
        df_mezclado = df.sample(frac=1).reset_index(drop=True)
        print(df_mezclado)

        total_duplicados = df_mezclado.duplicated().sum()
        porcentaje_duplicados = (total_duplicados/len(df_mezclado))*100

        print(f'El porcentaje de dupliciddad es: {porcentaje_duplicados:.2f}%')
        print(df_mezclado.shape)
        print('-------------------------------------------------------------------')
        self.limpieza(df_mezclado)
        
    
    def limpieza(self,data):
        
        limpieza = {
            'Estado de Mexico' : 'Edomex',
            'Peubla':'Puebla',
            'VeRacRuz': 'Veracruz'
        }
        data = data.copy()
        ###Hasta aqui es para que el diccionario de limpieza no le meta ruido a la funcion drop duplicates
        data.drop_duplicates(inplace=True)
        data['ciudad'] = data['ciudad'].replace(limpieza)

        
        data['fecha'] = pd.to_datetime(data['fecha'],dayfirst=True, errors='coerce', format='mixed')
        data['fecha_visual'] = data['fecha'].dt.strftime('%Y-%m-%d')
        data['ciudad'] = data['ciudad'].str.lower().str.strip()
        #data['edad'] = data['edad'].astype('Int64')
        data['ingresos'] = data['ingresos'].astype(float).round(2)
        
        print(data)
        
        #print(df[df.duplicated()==True])
        #Volver a ejecitar la funcion drop duplicates, pero esta si asignar el dataframe a una varible, despues de hacer el ajuste al tipo de dato
        data = data.drop_duplicates() 
        total_duplicados = data.duplicated().sum()
        porcentaje_duplicados = (total_duplicados/len(data))*100
#
        print(f'El porcentaje de dupliciddad es: {porcentaje_duplicados:.2f}%')
        #PORCENTAJE DE NULOS
        porcentaje_nulos = (data.isnull().sum()/len(data)) * 100
        print("Este es el porcentaje de nulos")
        print(porcentaje_nulos)
        
        data['f_edad_imposible'] = ((data['edad'] > 100) | (data['edad'] < 0)).fillna('False').astype('int8')
        print(data[data['f_edad_imposible'] ==1])
        data['f_ingreso_negativo'] = (data['ingresos']<0).astype('int8')
        #data.loc[data['ingresos'] < 0, 'ingresos'] = 1
        print(data[data['f_ingreso_negativo'] ==1])

        ##Agregar las columnas con datos nulos
        col_criticas = ['edad','ingresos','ciudad']
##
        for col in col_criticas:
            data[f'nulo_col_{col}'] = data[col].isnull().astype('int8')
##
        print(data)
        #data.to_csv('final.csv')
        print(data.fecha_visual)


        