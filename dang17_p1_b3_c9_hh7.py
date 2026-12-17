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

def bt_dang17_p1_b3_c9_hh7(self):
    # Dạng 17: So sánh tổng độ dài từ điểm nằm trong tam giác (Bài 9.12 SGK)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (4.4,0);\n'
        '\\coordinate (C) at (1.3,2.8);\n'
        '\\coordinate (M) at (1.7,0.7);\n'
        '\\coordinate (N) at (2.87,1.38);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(N) (M)--(B);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above] {$C$};\n'
        '\\fill (M) circle (1pt) node[above left] {$M$};\n'
        '\\fill (N) circle (1pt) node[above right] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho điểm $M$ nằm bên trong $\\Delta ABC$, tia $AM$ cắt cạnh $BC$ tại $N$ (như hình vẽ). Khẳng định nào sau đây là \\textbf{đúng}? %s' % tikz)
    da = '$MA + MB < NA + NB < CA + CB$'
    distractors = [
        '$MA + MB > NA + NB > CA + CB$',
        '$NA + NB < MA + MB < CA + CB$',
        '$CA + CB < MA + MB < NA + NB$'
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Trong $\\Delta MNB$, ta có $MB < MN + NB \\Rightarrow MA + MB < MA + MN + NB = NA + NB$.\\\\\n'
               'Trong $\\Delta ANC$, ta có $NA < CA + CN \\Rightarrow NA + NB < CA + CN + NB = CA + CB$.\\\\\n'
               'Do đó $MA + MB < NA + NB < CA + CB$.')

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
