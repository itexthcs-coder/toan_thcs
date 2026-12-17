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

def bt_dang11_p1_b4_c9_hh7(self):
    ga = random.choice([4, 6, 8])
    gn = random.choice([2, 3, 4])
    am = ga * 3 // 2
    bn = gn * 3
    tot = am + bn

    noidungcauhoi = ('Cho $\\Delta ABC$ có hai đường trung tuyến $AM$ và $BN$ cắt nhau tại trọng tâm $G$. Biết $GA = %s\\text{ cm}$ và $GN = %s\\text{ cm}$, tổng độ dài hai đường trung tuyến $AM + BN$ bằng:'
                     % (ga, gn))
    da = '$%s\\text{ cm}$' % tot
    distractors = [
        '$%s\\text{ cm}$' % (ga + gn),
        '$%s\\text{ cm}$' % (tot + 3),
        '$%s\\text{ cm}$' % (tot - 2)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Vì $G$ là trọng tâm $\\Delta ABC$ nên $GA = \\dfrac{2}{3}AM \\Rightarrow AM = \\dfrac{3}{2} \\cdot %s = %s\\text{ cm}$ và $BN = 3GN = 3 \\cdot %s = %s\\text{ cm}$. Vậy $AM + BN = %s + %s = %s\\text{ cm}$.'
               % (ga, am, gn, bn, am, bn, tot))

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
