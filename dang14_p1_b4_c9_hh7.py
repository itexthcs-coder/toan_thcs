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

def bt_dang14_p1_b4_c9_hh7(self):
    ang_A = random.choice([56, 68, 84, 108])
    half_A = ang_A // 2
    ang_BIC = 90 + half_A

    noidungcauhoi = ('Trong $\\Delta ABC$, hai đường phân giác của $\\widehat{B}$ và $\\widehat{C}$ cắt nhau tại $I$ với $\\widehat{BIC} = %s^{\\circ}$. Số đo góc $\\widehat{IAC}$ bằng bao nhiêu?' % ang_BIC)
    da = '$%s^{\\circ}$' % half_A
    distractors = [
        '$%s^{\\circ}$' % ang_A,
        '$%s^{\\circ}$' % (180 - ang_BIC),
        '$%s^{\\circ}$' % (half_A + 10)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Trong $\\Delta IBC$, $\\widehat{IBC} + \\widehat{ICB} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$. Suy ra $\\widehat{B} + \\widehat{C} = 2 \\cdot %s^{\\circ} = %s^{\\circ}$, do đó $\\widehat{BAC} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$. Vì ba đường phân giác đồng quy tại $I$ nên $AI$ là phân giác của $\\widehat{BAC}$, suy ra $\\widehat{IAC} = \\dfrac{%s^{\\circ}}{2} = %s^{\\circ}$.'
               % (ang_BIC, 180 - ang_BIC, 180 - ang_BIC, 2 * (180 - ang_BIC), 2 * (180 - ang_BIC), ang_A, ang_A, half_A))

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
