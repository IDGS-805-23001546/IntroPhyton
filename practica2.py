#deinicion de funciones 

def suma(a, b):
    return a+b

def resta(a, b):
    return a-b

def multiplicacion(a, b):
    return a*b

def division(a, b):
    return a/b

#Funcion para el menu 

def menu():
    while True:
        print("Menu de Operaciones")
        print('1. Suma')
        print('2. Resta')
        print('3. Multiplicacion')
        print('4. Division')
        print('1. Salir') 
        
        opcion= input('Elige una pcion (1-5)')
        
        if opcion == '5':
            print('saliendo')
            break
        if opcion in ['1','2', '3', '4']:
            num1 = int(input("Ingresa el primer numero:"))
            num2 = int(input('Ingresa el segundo numero:'))
            
            if opcion == '1':
                print('Resultado:',suma(num1, num2))
                
            elif opcion == '2':
                print('Resultado:', resta(num1, num2))
                
            elif opcion == '3' :
                print('Resultado:', multiplicacion(num1,num2))
                
            elif opcion == '4':
                print('Resultado:', division(num1, num2))
                
menu()
                