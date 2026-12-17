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

def bt_dang18_p1_b2_c9_hh7(self):
    # Dạng 18: So sánh tổng hai cạnh bên với hai lần đường cao hạ xuống đáy
    h_val = random.choice([4, 5, 6, 7])
    noidungcauhoi = ('Cho $\\Delta ABC$ nhọn có đường cao $AH = %s\\text{ cm}$ ($H$ nằm giữa $B$ và $C$). Khẳng định nào sau đây \\textbf{luôn đúng} về tổng độ dài $AB + AC$?' % h_val)
    da = '$AB + AC > %s\\text{ cm}$' % (2 * h_val)
    distractors = [
        '$AB + AC = %s\\text{ cm}$' % (2 * h_val),
        '$AB + AC < %s\\text{ cm}$' % (2 * h_val),
        '$AB + AC \\le %s\\text{ cm}$' % (2 * h_val)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Vì $AH$ là đường vuông góc còn $AB$ và $AC$ là các đường xiên kẻ từ $A$ đến đường thẳng $BC$, nên $AB > AH = %s\\text{ cm}$ và $AC > AH = %s\\text{ cm}$. Cộng vế theo vế suy ra $AB + AC > 2AH = %s\\text{ cm}$.' % (h_val, h_val, 2 * h_val))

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
