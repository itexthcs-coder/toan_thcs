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

def bt_dang15_p4_b1_c8_ds7(self):
    # Dạng 15: Chứng minh tổng quát tính chắc chắn/không thể trên tập chứa tham số n in N
    a = random.choice([1, 3, 5])
    noidungcauhoi = ('Với mỗi số tự nhiên $n$, xét tập hợp $S = \\{2n + %s; 2n + %s; 2n + %s\\}$. Chọn ngẫu nhiên đồng thời hai số phân biệt $x, y$ từ tập hợp $S$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Chứng minh rằng biến cố "$x + y$ chia hết cho $2$" luôn là biến cố chắc chắn với mọi $n \\in \\mathbb{N}$.\n'
                     '\\item Chứng minh rằng biến cố "$x \\cdot y$ là số chẵn" luôn là biến cố không thể với mọi $n \\in \\mathbb{N}$.\n'
                     '\\end{enumEX}' % (a, a + 2, a + 4))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Vì $n \\in \\mathbb{N}$ nên $2n$ luôn là số chẵn, mà $%s; %s; %s$ đều là các số lẻ nên cả ba phần tử của $S$ đều là số lẻ với mọi $n \\in \\mathbb{N}$.\\\\\n'
               'Tổng của hai số lẻ bất kỳ luôn là số chẵn (chia hết cho $2$). Vậy biến cố "$x + y$ chia hết cho $2$" luôn xảy ra với mọi $n \\in \\mathbb{N}$, tức là biến cố chắc chắn.\n'
               '\\item Tích của hai số lẻ luôn là một số lẻ (không chia hết cho $2$). Do $x$ và $y$ đều là số lẻ nên $x \\cdot y$ không bao giờ là số chẵn với mọi $n \\in \\mathbb{N}$. Vậy đây là biến cố không thể.\n'
               '\\end{enumEX}' % (a, a + 2, a + 4))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
