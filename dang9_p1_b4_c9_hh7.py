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

def bt_dang9_p1_b4_c9_hh7(self):
    mode = random.choice(['from_GN', 'from_GB'])
    if mode == 'from_GN':
        gn = random.choice([Decimal('1.5'), Decimal('2'), Decimal('2.5'), Decimal('3')])
        gb = gn * 2
        nb = gn * 3
        noidungcauhoi = ('Cho $\\Delta ABC$ có đường trung tuyến $BN$ và trọng tâm $G$, biết $GN = %s\\text{ cm}$. Độ dài các đoạn thẳng $GB$ và $NB$ lần lượt là:' % fmt_num(gn))
        da = '$GB = %s\\text{ cm}$ và $NB = %s\\text{ cm}$' % (fmt_num(gb), fmt_num(nb))
        distractors = [
            '$GB = %s\\text{ cm}$ và $NB = %s\\text{ cm}$' % (fmt_num(gn), fmt_num(gb)),
            '$GB = %s\\text{ cm}$ và $NB = %s\\text{ cm}$' % (fmt_num(nb), fmt_num(gb * 2)),
            '$GB = %s\\text{ cm}$ và $NB = %s\\text{ cm}$' % (fmt_num(gb), fmt_num(gn * 2))
        ]
        loigiai = ('Vì $G$ là trọng tâm $\\Delta ABC$ nên $GB = 2GN = 2 \\cdot %s = %s\\text{ cm}$ và $NB = 3GN = 3 \\cdot %s = %s\\text{ cm}$.'
                   % (fmt_num(gn), fmt_num(gb), fmt_num(gn), fmt_num(nb)))
    else:
        gb = random.choice([4, 6, 8, 10])
        gn = gb // 2
        nb = gb + gn
        noidungcauhoi = ('Cho $\\Delta ABC$ có đường trung tuyến $BN$ và trọng tâm $G$, biết $GB = %s\\text{ cm}$. Độ dài các đoạn thẳng $GN$ và $NB$ lần lượt là:' % gb)
        da = '$GN = %s\\text{ cm}$ và $NB = %s\\text{ cm}$' % (gn, nb)
        distractors = [
            '$GN = %s\\text{ cm}$ và $NB = %s\\text{ cm}$' % (gb, nb),
            '$GN = %s\\text{ cm}$ và $NB = %s\\text{ cm}$' % (gn, gb * 2),
            '$GN = %s\\text{ cm}$ và $NB = %s\\text{ cm}$' % (gb * 2, gb * 3)
        ]
        loigiai = ('Vì $G$ là trọng tâm $\\Delta ABC$ nên $GN = \\dfrac{1}{2}GB = \\dfrac{%s}{2} = %s\\text{ cm}$ và $NB = GB + GN = %s + %s = %s\\text{ cm}$.'
                   % (gb, gn, gb, gn, nb))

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
