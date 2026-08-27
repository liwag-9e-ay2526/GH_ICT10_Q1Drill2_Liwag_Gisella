# Working with Numbers
from pyscript import display, document

# Adding operation
def add_num(e):
    document.getElementById('ans_box').innerHTML = ""
    x = float(document.getElementById('num1').value)
    y = float(document.getElementById('num2').value)
    display(f'The sum is {x + y}', target='ans_box')

# Subtracting operation
def sub_num(e):
    document.getElementById('ans_box').innerHTML = ""
    x = float(document.getElementById('num1').value)
    y = float(document.getElementById('num2').value)
    display(f'The difference is {x - y}', target='ans_box')

# Multiplying operation
def mul_num(e):
    document.getElementById('ans_box').innerHTML = ""
    x = float(document.getElementById('num1').value)
    y = float(document.getElementById('num2').value)
    display(f'The product is {x * y}', target='ans_box')

# Dividing operation
def div_num(e):
    document.getElementById('ans_box').innerHTML = ""
    x = float(document.getElementById('num1').value)
    y = float(document.getElementById('num2').value)
    display(f'The quotient is {x / y}', target='ans_box')

# Floor division operation
def fdiv_num(e):
    document.getElementById('ans_box').innerHTML = ""
    x = float(document.getElementById('num1').value)
    y = float(document.getElementById('num2').value)
    display(f'The floor division is {x // y}', target='ans_box')

# Modulo operation
def mod_num(e):
    document.getElementById('ans_box').innerHTML = ""
    x = float(document.getElementById('num1').value)
    y = float(document.getElementById('num2').value)
    display(f'The remainder is {x % y}', target='ans_box')

# Exponentiation operation
def exp_num(e):
    document.getElementById('ans_box').innerHTML = ""
    x = float(document.getElementById('num1').value)
    y = float(document.getElementById('num2').value)
    display(f'{x} raised to {y} is {x ** y}', target='ans_box')