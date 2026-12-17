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

def bt_dang3_p4_b3_c9_hh7(self):
    a1, b1 = random.choice([(4, 7), (5, 8), (6, 10)])
    a2, b2 = random.choice([(3, 7), (4, 9), (5, 11)])
    p1_1 = 2 * a1 + b1
    p1_2 = 2 * b1 + a1
    p2 = 2 * b2 + a2

    noidungcauhoi = (
        'Giải các bài toán sau về tam giác cân:\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Một tam giác cân có hai cạnh độ dài là $%s\\text{ cm}$ và $%s\\text{ cm}$. Hãy tìm tất cả các giá trị có thể có của chu vi tam giác cân đó.\n'
        '\\item Một tam giác cân khác có hai cạnh độ dài là $%s\\text{ cm}$ và $%s\\text{ cm}$. Chứng minh chỉ có duy nhất một cách chọn cạnh bên hợp lệ và tính chu vi của tam giác cân này.\n'
        '\\end{enumEX}'
        % (a1, b1, a2, b2)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xét hai trường hợp của tam giác cân có hai cạnh $%s\\text{ cm}$ và $%s\\text{ cm}$:\\\\\\\\\n'
        '- \\textit{Trường hợp 1:} Cạnh bên bằng $%s\\text{ cm}$, cạnh đáy bằng $%s\\text{ cm}$. Vì $%s + %s = %s > %s$ nên thỏa mãn bất đẳng thức tam giác. Chu vi là $%s + %s + %s = %s\\text{ cm}$.\\\\\n'
        '- \\textit{Trường hợp 2:} Cạnh bên bằng $%s\\text{ cm}$, cạnh đáy bằng $%s\\text{ cm}$. Vì $%s + %s > %s$ nên thỏa mãn bất đẳng thức tam giác. Chu vi là $%s + %s + %s = %s\\text{ cm}$.\\\\\n'
        'Vậy chu vi tam giác cân có thể là $%s\\text{ cm}$ hoặc $%s\\text{ cm}$.\n'
        '\\item Với tam giác cân có hai cạnh $%s\\text{ cm}$ và $%s\\text{ cm}$:\\\\\\\\\n'
        '- Nếu cạnh bên bằng $%s\\text{ cm}$, cạnh đáy bằng $%s\\text{ cm}$ thì $%s + %s = %s < %s$, vi phạm bất đẳng thức tam giác (loại).\\\\\n'
        '- Nếu cạnh bên bằng $%s\\text{ cm}$, cạnh đáy bằng $%s\\text{ cm}$ thì $%s + %s > %s$ (thỏa mãn).\\\\\n'
        'Vậy chỉ có duy nhất một tam giác cân hợp lệ với chu vi là $%s + %s + %s = %s\\text{ cm}$.\n'
        '\\end{enumEX}'
        % (a1, b1, a1, b1, a1, a1, 2 * a1, b1, a1, a1, b1, p1_1,
           b1, a1, b1, a1, b1, b1, b1, a1, p1_2, p1_1, p1_2,
           a2, b2, a2, b2, a2, a2, 2 * a2, b2, b2, a2, b2, a2, b2, b2, b2, a2, p2)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
