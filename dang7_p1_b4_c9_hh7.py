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

def bt_dang7_p1_b4_c9_hh7(self):
    mode = random.choice(['bisector', 'median'])
    if mode == 'bisector':
        noidungcauhoi = ('Cho $\\Delta ABC$ có hai đường phân giác $AM$ ($M \\in BC$) và $BN$ ($N \\in AC$) cắt nhau tại điểm $I$. Kết luận nào sau đây \\textbf{đúng} về tia $CI$?')
        da = 'Tia $CI$ là tia phân giác của góc $\\widehat{ACB}$'
        distractors = [
            'Tia $CI$ vuông góc với cạnh $AB$',
            'Tia $CI$ đi qua trung điểm của cạnh $AB$',
            'Tia $CI$ chưa chắc là tia phân giác của góc $\\widehat{ACB}$'
        ]
        loigiai = ('Vì ba đường phân giác của $\\Delta ABC$ đồng quy tại một điểm, mà $I$ là giao điểm của hai đường phân giác $AM$ và $BN$, nên đường phân giác xuất phát từ đỉnh $C$ phải đi qua $I$. Do đó $CI$ là tia phân giác của góc $\\widehat{ACB}$.')
    else:
        noidungcauhoi = ('Cho $\\Delta ABC$ có hai đường trung tuyến $BN$ ($N \\in AC$) và $CP$ ($P \\in AB$) cắt nhau tại $G$. Gọi $M$ là giao điểm của tia $AG$ và cạnh $BC$. Kết luận nào sau đây \\textbf{đúng}?')
        da = '$AM$ là đường trung tuyến của $\\Delta ABC$ (tức $M$ là trung điểm $BC$)'
        distractors = [
            '$AM$ là đường phân giác của $\\Delta ABC$',
            '$AM$ vuông góc với $BC$ tại $M$',
            '$G$ nằm ở trung điểm của đoạn $AM$'
        ]
        loigiai = ('Vì ba đường trung tuyến của một tam giác đồng quy tại một điểm, nên giao điểm $G$ của $BN$ và $CP$ chính là trọng tâm $\\Delta ABC$. Do đó đường trung tuyến xuất phát từ đỉnh $A$ phải đi qua $G$, tức $AM$ là đường trung tuyến của $\\Delta ABC$.')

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
