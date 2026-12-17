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

def bt_dang18_p1_b3_c9_hh7(self):
    # Dạng 18: Đánh giá đoạn thẳng nối đỉnh với điểm trên cạnh đối diện qua nửa chu vi (Bài 9.13 SGK)
    P = random.choice([18, 22, 24, 28])
    half_P = P // 2
    ans_max = half_P - 1

    noidungcauhoi = ('Cho $\\Delta ABC$ có chu vi bằng $%s\\text{ cm}$, lấy điểm $D$ nằm giữa $B$ và $C$. Nếu độ dài đoạn thẳng $AD$ (tính theo $\\text{cm}$) là một số nguyên thì giá trị lớn nhất có thể của $AD$ bằng bao nhiêu?' % P)
    da = '$%s\\text{ cm}$' % ans_max
    distractors = [
        '$%s\\text{ cm}$' % half_P,
        '$%s\\text{ cm}$' % (half_P + 1),
        '$%s\\text{ cm}$' % P
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Áp dụng bất đẳng thức tam giác cho $\\Delta ABD$ và $\\Delta ACD$: $AD < AB + BD$ và $AD < AC + CD$.\\\\\n'
               'Cộng vế theo vế suy ra $2AD < AB + AC + (BD + CD) = AB + AC + BC = %s\\text{ cm}$, hay $AD < \\dfrac{%s}{2} = %s\\text{ cm}$.\\\\\n'
               'Vì $AD$ là số nguyên nên giá trị lớn nhất có thể của $AD$ là $%s\\text{ cm}$.' % (P, P, half_P, ans_max))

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
