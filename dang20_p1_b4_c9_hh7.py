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

def bt_dang20_p1_b4_c9_hh7(self):
    bc, p_gbc = random.choice([(10, 22), (8, 20), (12, 26), (9, 23)])
    sum_bg_cg = p_gbc - bc
    tot_med = sum_bg_cg * 3 // 2

    noidungcauhoi = ('Cho $\\Delta ABC$ có hai đường trung tuyến $BM$ và $CN$ cắt nhau tại trọng tâm $G$. Biết $BC = %s\\text{ cm}$ và chu vi của $\\Delta GBC$ bằng $%s\\text{ cm}$. Tổng độ dài hai đường trung tuyến $BM + CN$ bằng:'
                     % (bc, p_gbc))
    da = '$%s\\text{ cm}$' % tot_med
    distractors = [
        '$%s\\text{ cm}$' % sum_bg_cg,
        '$%s\\text{ cm}$' % (sum_bg_cg * 2 // 3),
        '$%s\\text{ cm}$' % (tot_med + 3)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Từ chu vi $\\Delta GBC$ bằng $%s\\text{ cm}$ và $BC = %s\\text{ cm}$, ta có $GB + GC = %s - %s = %s\\text{ cm}$. Vì $G$ là trọng tâm nên $GB = \\dfrac{2}{3}BM$ và $GC = \\dfrac{2}{3}CN$, suy ra $\\dfrac{2}{3}(BM + CN) = %s \\Rightarrow BM + CN = \\dfrac{3}{2} \\cdot %s = %s\\text{ cm}$.'
               % (p_gbc, bc, p_gbc, bc, sum_bg_cg, sum_bg_cg, sum_bg_cg, tot_med))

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
