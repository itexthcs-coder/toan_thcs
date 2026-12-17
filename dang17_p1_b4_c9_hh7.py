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

def bt_dang17_p1_b4_c9_hh7(self):
    am = random.choice([6, 9, 12, 15])
    im = am // 3
    ia = 2 * im

    noidungcauhoi = ('Cho $\\Delta ABC$ là tam giác đều có đường trung tuyến $AM = %s\\text{ cm}$. Gọi $I$ là giao điểm của ba đường phân giác trong $\\Delta ABC$. Khoảng cách từ điểm $I$ đến cạnh $BC$ bằng bao nhiêu?' % am)
    da = '$%s\\text{ cm}$' % im
    distractors = [
        '$%s\\text{ cm}$' % ia,
        '$%s\\text{ cm}$' % (am // 2),
        '$%s\\text{ cm}$' % am
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Trong tam giác đều $ABC$, $AM$ vừa là đường trung tuyến vừa là đường phân giác và vuông góc với $BC$ tại $M$. Đồng thời giao điểm $I$ của ba đường phân giác trùng với trọng tâm $G$, nên $IM = \\dfrac{1}{3}AM = \\dfrac{%s}{3} = %s\\text{ cm}$. Vì $IM \\perp BC$ nên khoảng cách từ $I$ đến $BC$ bằng $%s\\text{ cm}$.' % (am, im, im))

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
