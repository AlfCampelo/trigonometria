from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt

from trigonometria import *
from utils_json import registrar_resultado, mostrar_json


console = Console()


def pedir_float(mensaje: str) -> float:
    while True:
        try:
            val = float(Prompt.ask(mensaje))
            if val <= 0:
                raise ValueError
            return val
        except ValueError:
            console.print('[red]Ingresa un número válido mayor que cero.')


def mostrar_menu():
    table = Table(title='📐 MENÚ TRIGONOMETRÍA', style='bold blue')

    table.add_column('Opción', style='yellow')
    table.add_column('Descripción')

    opciones = [
        ('1', 'Hallar hipotenusa (catetos)'),
        ('2', 'Hallar cateto + ángulos (hipotenusa + cateto)'),
        ('3', 'Hallar seno (hipotenusa + cateto opuesto)'),
        ('4', 'Hallar coseno (hipotenusa + cateto adyacente)'),
        ('5', 'Hallar tangente (catetos)'),
        ('6', 'Hallar un ángulo (seno, coseno o tangente)'),
        ('7', 'Hallar catetos (hipotenusa + ángulo)'),
        ('8', 'Hallar hipotenusa y cateto opuesto(cateto adyacente + angulo)'),
        ('9', 'Hallar hipotenusa y cateto adyacente (cateto opuesto + angulo)'),
        ('10', 'Mostrar JSON)'),
        ('11', 'Salir'),
    ]

    for op, desc in opciones:
        table.add_row(op, desc)

    console.print(table)


def menu():
    while True:
        mostrar_menu()
        opcion = Prompt.ask('Elige una opción', choices=[str(i) for i in range(1, 12)])


        # ================ OPCIÓN 1 ================
        if opcion == '1':
            ca = pedir_float('Cateto adyacente')
            co = pedir_float('Cateto opuesto')

            r = hallar_hipotenusa(ca, co)

            console.print(Panel(f'Hipotenusa = [bold green]{r.hipotenusa}[/bold green]'))

            registrar_resultado(**r.__dict__)

        # ================ OPCIÓN 2 ================
        elif opcion == '2':
            tipo = Prompt.ask('Tipo de cateto (co/ca)', choices=['co', 'ca'])
            cateto = pedir_float('Valor del cateto')
            h = pedir_float('Hipotenusa')

            r = hallar_cateto_angulos(tipo, cateto, h)

            console.print(Panel(
                f'Otro cateto = {r.otro_cateto}\n'
                f'Ángulo opuesto = {r.angulo_opuesto}°\n'
                f'Ángulo adyacente = {r.angulo_adyacente}°\n',
                title='Resultado',
                style='green'
            ))

            registrar_resultado(**r.__dict__)

        # ================ OPCIÓN 3 ================
        elif opcion == '3':
            co = pedir_float('Cateto opuesto')
            h = pedir_float('Hipotenusa')

            r = hallar_seno(co, h)

            console.print(Panel(f'Seno = {r.resultado}', style='green'))
            registrar_resultado(**r.__dict__)

        # ================ OPCIÓN 4 ================            
        elif opcion == '4':
            ca = pedir_float('Cateto adyacente')
            h = pedir_float('Hipotenusa')
            r = hallar_coseno(ca, h)
            console.print(Panel(f'Coseno = {r.resultado}', style='green'))
            registrar_resultado(**r.__dict__)

        # ================ OPCIÓN 5 ================
        elif opcion == '5':
            co = pedir_float('Cateto opuesto')
            ca = pedir_float('Cateto adyacente')
            r = hallar_tangente(co, ca)
            console.print(Panel(f'Tangente = {r.resultado}', style='green'))
            registrar_resultado(**r.__dict__)

        # ================ OPCIÓN 6 ================
        elif opcion == '6':
            tipo = Prompt.ask('Calcular por', choices=['seno', 'coseno', 'tangente'])

            if tipo == 'seno':
                s = float(Prompt.ask('Introduce el seno'))
                r = hallar_angulo_por_seno(s)

            elif tipo == 'coseno':
                c = float(Prompt.ask('Introduce el coseno'))
                r = hallar_angulo_por_coseno(c)

            else: 
                t = float(Prompt.ask('Introduce la tangente'))
                r = hallar_angulo_por_tangente(t)

            console.print(Panel(f'Ángulo = {r.angulo}', style='green'))
            registrar_resultado(**r.__dict__)

        # ================ OPCIÓN 7 ================
        elif opcion == '7':
            h = pedir_float('Hipotenusa')
            ang = pedir_float('Ángulo')
            r = hallar_catetos_por_hipotenusa_angulo(h, ang)

            console.print(Panel(
                f'Cateto opuesto = {r.cateto_opuesto}\n'
                f'Cateto adyacente = {r.cateto_adyacente}',
                style='green'
            ))
            registrar_resultado(**r.__dict__)

        # ================ OPCIÓN 8 ================
        elif opcion == '8':
            ca = pedir_float('Cateto adyacente')
            ang = pedir_float('Ángulo')
            r = hallar_hipotenusa_y_cat_op_por_cat_ad_y_angulo(ca, ang)

            console.print(Panel(
                f'Hipotenusa = {r.hipotenusa}\n'
                f'Cateto opuesto = {r.cateto_opuesto}',
                style='green'
            ))
            registrar_resultado(**r.__dict__)

        # ================ OPCIÓN 9 ================
        elif opcion == '9':
            co = pedir_float('Cateto opuesto')
            ang = pedir_float('Ángulo')
            r = hallar_hipotenusa_y_cat_ad_por_cat_op_y_angulo(co, ang)

            console.print(Panel(
                f'Hipotenusa = {r.hipotenusa}\n'
                f'Cateto adyacente = {r.cateto_adyacente}',
                style='green'
            ))
            registrar_resultado(**r.__dict__)

        # ================ OPCIÓN 10 ================
        elif opcion == '10':
            mostrar_json()

        # ================ OPCIÓN 11 ================
        elif opcion == '11':
            console.print('[bold red]Hasta pronto 👋[/bold red]"')
            break
                
                



        
