# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        if val == 0:
            return '0'
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%g' % round(val, 6))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    if isinstance(val, (Rational, frac)):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang11_p4_b3_c9_hh7(self):
    a, b, c = random.choice([(3, 5, 4), (4, 6, 5), (2, 5, 3)])
    p, q = random.choice([(2, 4), (3, 5), (1, 6)])
    x0 = random.choice([2, 3])
    s1, s2, s3 = x0 + a, x0 + b, 2 * x0 + c
    P_val = s1 + s2 + s3
    pairs = sorted([(s1, 'BC', '\\widehat{A}'), (s2, 'AC', '\\widehat{B}'), (s3, 'AB', '\\widehat{C}')], key=lambda t: t[0])

    noidungcauhoi = (
        'Cho hai bộ ba đoạn thẳng có độ dài phụ thuộc vào số dương $x > 0$ (đơn vị $\\text{cm}$):\\\\\\\\\n'
        '- Bộ A: $(x + %s); (x + %s); (2x + %s)$;\\\\\n'
        '- Bộ B: $(x + %s); (x + %s); (2x + %s)$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh rằng với mọi $x > 0$, Bộ A luôn là độ dài ba cạnh của một tam giác, còn Bộ B không bao giờ lập thành tam giác.\n'
        '\\item Trong Bộ A, đặt $BC = x + %s$, $AC = x + %s$, $AB = 2x + %s$. Với $x = %s$, hãy tính chu vi $\\Delta ABC$ và sắp xếp ba góc của $\\Delta ABC$ theo thứ tự từ bé đến lớn.\n'
        '\\end{enumEX}'
        % (a, b, c, p, q, p + q, a, b, c, x0)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Với mọi $x > 0$:\\\\\\\\\n'
        '- Xét Bộ A: $(x + %s) + (x + %s) = 2x + %s > 2x + %s$; $(x + %s) + (2x + %s) = 3x + %s > x + %s$; $(x + %s) + (2x + %s) = 3x + %s > x + %s$. Cả ba bất đẳng thức tam giác đều thỏa mãn nên Bộ A luôn lập thành tam giác.\\\\\n'
        '- Xét Bộ B: $(x + %s) + (x + %s) = 2x + %s$, bằng đúng độ dài đoạn thứ ba nên vi phạm bất đẳng thức tam giác với mọi $x > 0$.\n'
        '\\item Khi $x = %s$, ta có $BC = %s\\text{ cm}$, $AC = %s\\text{ cm}$, $AB = %s\\text{ cm}$.\\\\\n'
        'Chu vi $\\Delta ABC$ là $%s + %s + %s = %s\\text{ cm}$.\\\\\n'
        'Vì $%s < %s < %s$ nên theo thứ tự từ bé đến lớn ta có $%s < %s < %s$, suy ra thứ tự ba góc là $%s < %s < %s$.\n'
        '\\end{enumEX}'
        % (a, b, a + b, c, a, c, a + c, b, b, c, b + c, a,
           p, q, p + q,
           x0, s1, s2, s3, s1, s2, s3, P_val,
           pairs[0][0], pairs[1][0], pairs[2][0],
           pairs[0][1], pairs[1][1], pairs[2][1],
           pairs[0][2], pairs[1][2], pairs[2][2])
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
