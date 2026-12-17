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

def bt_dang10_p1_b4_c9_hh7(self):
    mode = random.choice(['iso', 'equi'])
    if mode == 'iso':
        noidungcauhoi = ('Cho $\\Delta ABC$ cân tại $A$, gọi $I$ là giao điểm của ba đường phân giác trong tam giác. Khẳng định nào sau đây \\textbf{đúng}?')
        da = 'Điểm $I$ nằm trên đường trung tuyến xuất phát từ đỉnh $A$ của $\\Delta ABC$'
        distractors = [
            'Điểm $I$ luôn là trung điểm của đường trung tuyến xuất phát từ đỉnh $A$',
            'Điểm $I$ nằm trên cạnh đáy $BC$',
            'Điểm $I$ cách đều ba đỉnh $A, B, C$'
        ]
        loigiai = ('Theo Ví dụ 2 trong bài học: Trong $\\Delta ABC$ cân tại $A$, đường phân giác $AI$ xuất phát từ đỉnh $A$ đồng thời là đường trung tuyến xuất phát từ đỉnh $A$. Vậy $I$ nằm trên đường trung tuyến xuất phát từ đỉnh $A$.')
    else:
        noidungcauhoi = ('Cho $\\Delta ABC$ là một tam giác đều. Điểm cách đều ba cạnh của tam giác đều đó là:')
        da = 'trọng tâm của $\\Delta ABC$'
        distractors = [
            'trung điểm của cạnh $BC$',
            'một điểm nằm ngoài $\\Delta ABC$',
            'trung điểm của một đường trung tuyến'
        ]
        loigiai = ('Theo Vận dụng 2 trong bài học: Trong tam giác đều, ba đường phân giác đồng thời là ba đường trung tuyến, nên giao điểm ba đường phân giác (điểm cách đều ba cạnh) chính là trọng tâm của tam giác đều đó.')

    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
