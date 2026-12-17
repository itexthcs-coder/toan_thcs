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

def bt_dang8_p1_b4_c9_hh7(self):
    am = random.choice([Decimal('7.5'), Decimal('9'), Decimal('10.5'), Decimal('12'), Decimal('15')])
    ga = am * Decimal(2) / Decimal(3)
    gm = am / Decimal(3)
    ask = random.choice(['GA', 'GM'])
    if ask == 'GA':
        noidungcauhoi = ('Cho $\\Delta ABC$ có đường trung tuyến $AM = %s\\text{ cm}$ và trọng tâm $G$. Độ dài đoạn thẳng $GA$ bằng:' % fmt_num(am))
        da = '$%s\\text{ cm}$' % fmt_num(ga)
        distractors = [
            '$%s\\text{ cm}$' % fmt_num(gm),
            '$%s\\text{ cm}$' % fmt_num(am / Decimal(2)),
            '$%s\\text{ cm}$' % fmt_num(am)
        ]
        loigiai = ('Vì $G$ là trọng tâm của $\\Delta ABC$ nên $GA = \\dfrac{2}{3}AM = \\dfrac{2}{3} \\cdot %s = %s\\text{ cm}$.' % (fmt_num(am), fmt_num(ga)))
    else:
        noidungcauhoi = ('Cho $\\Delta ABC$ có đường trung tuyến $AM = %s\\text{ cm}$ và trọng tâm $G$. Độ dài đoạn thẳng $GM$ bằng:' % fmt_num(am))
        da = '$%s\\text{ cm}$' % fmt_num(gm)
        distractors = [
            '$%s\\text{ cm}$' % fmt_num(ga),
            '$%s\\text{ cm}$' % fmt_num(am / Decimal(2)),
            '$%s\\text{ cm}$' % fmt_num(am)
        ]
        loigiai = ('Vì $G$ là trọng tâm của $\\Delta ABC$ nên $GM = \\dfrac{1}{3}AM = \\dfrac{1}{3} \\cdot %s = %s\\text{ cm}$.' % (fmt_num(am), fmt_num(gm)))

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
