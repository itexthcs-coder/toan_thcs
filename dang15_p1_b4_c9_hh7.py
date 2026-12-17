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

def bt_dang15_p1_b4_c9_hh7(self):
    m = random.choice([Decimal('5.4'), Decimal('6.8'), Decimal('7.5'), Decimal('9')])
    mode = random.choice(['median_iso', 'bisector_iso'])
    if mode == 'median_iso':
        gc = m * Decimal(2) / Decimal(3)
        gn = m / Decimal(3)
        noidungcauhoi = ('Cho $\\Delta ABC$ cân tại $A$ có hai đường trung tuyến $BM$ và $CN$ cắt nhau tại trọng tâm $G$. Biết $BM = %s\\text{ cm}$, độ dài đoạn thẳng $GC$ bằng:' % fmt_num(m))
        da = '$%s\\text{ cm}$' % fmt_num(gc)
        distractors = [
            '$%s\\text{ cm}$' % fmt_num(m),
            '$%s\\text{ cm}$' % fmt_num(gn),
            '$%s\\text{ cm}$' % fmt_num(m / Decimal(2))
        ]
        loigiai = ('Trong tam giác cân tại $A$, hai đường trung tuyến ứng với hai cạnh bên bằng nhau nên $CN = BM = %s\\text{ cm}$. Vì $G$ là trọng tâm nên $GC = \\dfrac{2}{3}CN = \\dfrac{2}{3} \\cdot %s = %s\\text{ cm}$.'
                   % (fmt_num(m), fmt_num(m), fmt_num(gc)))
    else:
        noidungcauhoi = ('Cho $\\Delta ABC$ cân tại $A$ có $BE$ và $CF$ là hai đường phân giác ($E \\in AC, F \\in AB$) cắt nhau tại $I$. Biết $BE = %s\\text{ cm}$, độ dài đường phân giác $CF$ bằng:' % fmt_num(m))
        da = '$%s\\text{ cm}$' % fmt_num(m)
        distractors = [
            '$%s\\text{ cm}$' % fmt_num(m * Decimal(2) / Decimal(3)),
            '$%s\\text{ cm}$' % fmt_num(m / Decimal(2)),
            '$%s\\text{ cm}$' % fmt_num(m + Decimal('1.2'))
        ]
        loigiai = ('Xét $\\Delta BEC$ và $\\Delta CFB$ có $\\widehat{EBC} = \\widehat{FCB}$ (vì $\\Delta ABC$ cân tại $A$, $BE$ và $CF$ là phân giác), $BC$ chung, $\\widehat{ECB} = \\widehat{FBC}$, suy ra $\\Delta BEC = \\Delta CFB$ (g.c.g). Do đó $CF = BE = %s\\text{ cm}$.' % fmt_num(m))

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
