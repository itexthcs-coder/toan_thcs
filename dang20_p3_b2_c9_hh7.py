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

def bt_dang20_p3_b2_c9_hh7(self):
    # Dạng 20: Hải đăng A cách bờ biển thẳng d, hai tàu B và C ở hai phía H (HB < HC), lấy K đối xứng -> tính góc KAC
    alpha = random.choice([22, 26, 30])
    beta = random.choice([48, 54, 60])
    kac = beta - alpha
    kq_str = str(kac)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-2.2,0);\n'
        '\\coordinate (R) at (3.6,0);\n'
        '\\coordinate (B) at (-1.3,0);\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (K) at (1.3,0);\n'
        '\\coordinate (C) at (2.9,0);\n'
        '\\coordinate (A) at (0,2.5);\n'
        '\\draw[line width=1pt] (L)--(R) (A)--(B) (A)--(H) (A)--(C);\n'
        '\\draw[line width=1pt, dashed] (A)--(K);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below] {$B$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (K) circle (1pt) node[below] {$K$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\node[above right] at (R) {$d$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Từ trạm quan sát $A$ cách đường bờ biển thẳng $d$ theo đường vuông góc $AH$ ($H \\in d$), người ta quan sát hai tàu $B$ và $C$ nằm trên đường thẳng $d$ về hai phía khác nhau đối với $H$ với $HB < HC$. Biết $\\widehat{BAH} = %s^{\\circ}$ và $\\widehat{CAH} = %s^{\\circ}$. Trên tia $HC$ đánh dấu vị trí $K$ sao cho $HK = HB$. Tính số đo góc $\\widehat{KAC}$ (theo đơn vị độ). %s'
                     % (alpha, beta, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Hai tam giác vuông $\\Delta AHB$ và $\\Delta AHK$ (vuông tại $H$) có $AH$ chung và $HB = HK$, suy ra $\\Delta AHB = \\Delta AHK$ (hai cạnh góc vuông).\\\\\n'
               'Do đó $\\widehat{KAH} = \\widehat{BAH} = %s^{\\circ}$.\\\\\n'
               'Vì $HK = HB < HC$ và $K, C$ nằm cùng phía đối với $H$ nên $K$ nằm giữa $H$ và $C$, tia $AK$ nằm giữa hai tia $AH$ và $AC$.\\\\\n'
               'Vậy $\\widehat{KAC} = \\widehat{CAH} - \\widehat{KAH} = %s^{\\circ} - %s^{\\circ} = %s^{\\circ}$.'
               % (alpha, beta, alpha, kac))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
