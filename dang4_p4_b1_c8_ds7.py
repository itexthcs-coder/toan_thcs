import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP


def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        if val.numerator < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True

def is_square(n):
    if n < 0:
        return False
    r = int(n ** 0.5)
    return r * r == n

def fmt_set(vals):
    return '\\{' + '; '.join(fmt_num(v) for v in vals) + '\\}'

def classify_ev(bools):
    if all(bools):
        return 'biến cố chắc chắn'
    if not any(bools):
        return 'biến cố không thể'
    return 'biến cố ngẫu nhiên'

def bt_dang4_p4_b1_c8_ds7(self):
    # Dạng 4: Phép thử trên tập các ước nguyên dương của hợp số N
    N = random.choice([12, 18, 20, 24])
    divs = [i for i in range(1, N + 1) if N % i == 0]
    primes = [v for v in divs if is_prime(v)]
    noidungcauhoi = ('Gọi $U$ là tập hợp các ước nguyên dương của số $%s$. Chọn ngẫu nhiên một phần tử $x \\in U$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Viết tập hợp $U$ bằng cách liệt kê các phần tử.\n'
                     '\\item Phân loại và giải thích các biến cố: $A$: "$x$ là số chẵn"; $B$: "$x$ là số nguyên tố"; $C$: "$x$ là bội của $%s$".\n'
                     '\\item Hãy tìm số nguyên dương $k$ nhỏ nhất sao cho biến cố "$k$ chia hết cho $x$" là biến cố chắc chắn.\n'
                     '\\end{enumEX}' % (N, N + 1))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Tập hợp các ước nguyên dương của $%s$ là $U = %s$.\n'
               '\\item Trên tập $U = %s$:\\\\\n'
               '- $A$ là biến cố ngẫu nhiên (vì $1$ lẻ làm $A$ không xảy ra, $2$ chẵn làm $A$ xảy ra).\\\\\n'
               '- $B$ là biến cố ngẫu nhiên (vì $%s$ là số nguyên tố, còn $1$ không là số nguyên tố).\\\\\n'
               '- $C$ là biến cố không thể (vì mọi phần tử của $U$ đều nhỏ hơn $%s$ nên không có phần tử nào là bội của $%s$).\n'
               '\\item Để $k$ chia hết cho mọi ước $x$ của $%s$, $k$ phải là bội chung của mọi phần tử trong $U$. Vì $%s \\in U$ và mọi phần tử của $U$ đều là ước của $%s$ nên số nguyên dương $k$ nhỏ nhất là $k = %s$.\n'
               '\\end{enumEX}' % (N, fmt_set(divs), fmt_set(divs), primes[0], N + 1, N + 1, N, N, N, N))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
