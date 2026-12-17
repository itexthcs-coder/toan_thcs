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

def bt_dang10_p1_b3_c9_hh7(self):
    # Dạng 10: Nhận biết bất đẳng thức tam giác đúng từ hình vẽ hai tam giác chung cạnh AD
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.8,2.6);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (D) at (1.8,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Quan sát hình vẽ sau (với $D$ là điểm nằm giữa $B$ và $C$). Khẳng định nào sau đây \\textbf{luôn đúng}? %s' % tikz)
    da = '$AD < AB + BD$ và $AD < AC + CD$'
    distractors = [
        '$AD > AB + BD$',
        '$AB > AD + BD$',
        '$AC = AD + CD$'
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Áp dụng bất đẳng thức tam giác trong $\\Delta ABD$, ta có $AD < AB + BD$. Tương tự trong $\\Delta ACD$, ta có $AD < AC + CD$.')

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
