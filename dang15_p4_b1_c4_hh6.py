# -*- coding: utf-8 -*-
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
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang15_p4_b1_c4_hh6(self):
    x0 = random.choice([3, 5, 7, 9, 11, 13, 15])
    a0 = random.randint(4, 12)
    c0 = random.randint(3, 10)

    noidungcauhoi = (
        'Cho một hình tam giác đều cạnh $a$, một hình vuông cạnh $b$ và một hình lục giác đều cạnh $c$ (với $a, b, c$ là các số tự nhiên khác $0$, đơn vị xăng-ti-mét).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh rằng tổng chu vi của hình tam giác đều cạnh $a$ và hình lục giác đều cạnh $c$ luôn chia hết cho $3$ với mọi số tự nhiên $a, c$.\n'
        '\\item Khi ba hình có cùng độ dài cạnh $a = b = c = x$, chứng minh rằng tổng chu vi của cả ba hình luôn là số lẻ nếu $x$ là số lẻ, còn hiệu giữa chu vi hình lục giác đều và chu vi hình vuông luôn là số chẵn với mọi số tự nhiên $x$.\n'
        '\\item Áp dụng tính tổng chu vi ba hình khi $x = %s\\text{ cm}$ và kiểm tra tính chia hết cho $3$ của tổng chu vi hai hình đầu với $a = %s\\text{ cm}, c = %s\\text{ cm}$.\n'
        '\\end{enumEX}' % (x0, a0, c0)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chu vi hình tam giác đều cạnh $a$ là $3a$ và chu vi hình lục giác đều cạnh $c$ là $6c$.\\\\\n'
        'Tổng chu vi của hai hình là: $3a + 6c = 3(a + 2c)$.\\\\\n'
        'Vì $3(a + 2c)$ có thừa số $3$ (với $a, c \\in \\mathbb{N}^*$) nên tổng chu vi hai hình luôn chia hết cho $3$.\n'
        '\\item Khi $a = b = c = x$, tổng chu vi của cả ba hình là: $3x + 4x + 6x = 13x$.\\\\\n'
        'Nếu $x$ là số lẻ thì $13x$ là tích của hai số lẻ nên luôn là số lẻ.\\\\\n'
        'Hiệu giữa chu vi hình lục giác đều và chu vi hình vuông là: $6x - 4x = 2x$. Vì $2x$ luôn chia hết cho $2$ với mọi $x \\in \\mathbb{N}^*$ nên hiệu này luôn là số chẵn.\n'
        '\\item Với $x = %s\\text{ cm}$: tổng chu vi cả ba hình là $13 \\cdot %s = %s\\text{ (cm)}$ (là số lẻ).\\\\\n'
        'Với $a = %s\\text{ cm}, c = %s\\text{ cm}$: $3 \\cdot %s + 6 \\cdot %s = %s + %s = %s\\text{ (cm)}$, chia hết cho $3$ (vì $%s : 3 = %s$).\n'
        '\\end{enumEX}' % (x0, x0, 13 * x0, a0, c0, a0, c0, 3 * a0, 6 * c0, 3 * a0 + 6 * c0, 3 * a0 + 6 * c0, a0 + 2 * c0)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
