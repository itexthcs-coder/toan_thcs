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

def bt_dang1_p4_b3_c9_hh7(self):
    t1 = random.choice([(2, 3, 5), (3, 5, 8)])
    t2 = random.choice([(3, 6, 10), (2, 4, 7)])
    t3 = random.choice([(3, 4, 6), (4, 5, 7), (5, 7, 9)])
    P3 = t3[0] + t3[1] + t3[2]

    noidungcauhoi = (
        'Cho ba bộ ba đoạn thẳng có độ dài như sau:\\\\\\\\\n'
        'Bộ 1: $%s\\text{ cm}$; $%s\\text{ cm}$; $%s\\text{ cm}$;\\\\\n'
        'Bộ 2: $%s\\text{ cm}$; $%s\\text{ cm}$; $%s\\text{ cm}$;\\\\\n'
        'Bộ 3: $%s\\text{ cm}$; $%s\\text{ cm}$; $%s\\text{ cm}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hỏi bộ ba nào không thể là độ dài ba cạnh của một tam giác, bộ ba nào lập được thành một tam giác? Vì sao?\n'
        '\\item Với bộ ba lập được thành $\\Delta ABC$ (đặt $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$, $AC = %s\\text{ cm}$), hãy tính chu vi $\\Delta ABC$ và sắp xếp ba góc của $\\Delta ABC$ theo thứ tự từ bé đến lớn.\n'
        '\\end{enumEX}'
        % (t1[0], t1[1], t1[2], t2[0], t2[1], t2[2], t3[0], t3[1], t3[2], t3[0], t3[1], t3[2])
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xét độ dài lớn nhất so với tổng hai độ dài còn lại ở từng bộ ba:\\\\\\\\\n'
        '- Bộ 1 ($%s; %s; %s$): ta có $%s + %s = %s$, không nhỏ hơn độ dài thứ ba (vi phạm bất đẳng thức tam giác), nên Bộ 1 không thể là ba cạnh của một tam giác.\\\\\n'
        '- Bộ 2 ($%s; %s; %s$): ta có $%s + %s = %s < %s$, vi phạm bất đẳng thức tam giác, nên Bộ 2 cũng không thể là ba cạnh của một tam giác.\\\\\n'
        '- Bộ 3 ($%s; %s; %s$): ta có $%s + %s = %s > %s$, thỏa mãn điều kiện kiểm tra bất đẳng thức tam giác, nên Bộ 3 là độ dài ba cạnh của một tam giác.\n'
        '\\item Chu vi của $\\Delta ABC$ là $%s + %s + %s = %s\\text{ cm}$.\\\\\n'
        'Vì $AB < BC < AC$ ($%s < %s < %s$), nên theo định lí quan hệ giữa góc và cạnh đối diện, thứ tự ba góc từ bé đến lớn là: $\\widehat{C} < \\widehat{A} < \\widehat{B}$.\n'
        '\\end{enumEX}'
        % (t1[0], t1[1], t1[2], t1[0], t1[1], t1[0] + t1[1],
           t2[0], t2[1], t2[2], t2[0], t2[1], t2[0] + t2[1], t2[2],
           t3[0], t3[1], t3[2], t3[0], t3[1], t3[0] + t3[1], t3[2],
           t3[0], t3[1], t3[2], P3, t3[0], t3[1], t3[2])
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
