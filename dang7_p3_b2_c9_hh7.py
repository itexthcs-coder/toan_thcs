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

def bt_dang7_p3_b2_c9_hh7(self):
    # Dạng 7: Lấy điểm đối xứng K trên tia HN (HK = HM < HN) để so sánh AM, AN -> tính góc KAN
    alpha = random.choice([54, 62, 68, 74])
    beta = random.choice([28, 34, 38])
    kan = alpha - beta
    kq_str = str(kan)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-2.2,0);\n'
        '\\coordinate (R) at (3.6,0);\n'
        '\\coordinate (M) at (-1.4,0);\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (K) at (1.4,0);\n'
        '\\coordinate (N) at (2.8,0);\n'
        '\\coordinate (A) at (0,2.5);\n'
        '\\draw[line width=1pt] (L)--(R) (A)--(M) (A)--(H) (A)--(N) (A)--(K);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (K) circle (1pt) node[below] {$K$};\n'
        '\\fill (N) circle (1pt) node[below] {$N$};\n'
        '\\node[above right] at (R) {$d$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Từ điểm $A$ nằm ngoài đường thẳng $d$, kẻ đường vuông góc $AH$ ($H \\in d$). Lấy hai điểm $M, N$ thuộc $d$ nằm về hai phía đối với $H$ với $HM < HN$, biết $\\widehat{AMH} = %s^{\\circ}$ và $\\widehat{ANH} = %s^{\\circ}$. Trên tia $HN$ lấy điểm $K$ sao cho $HK = HM$. Tính số đo góc $\\widehat{KAN}$ (theo đơn vị độ). %s'
                     % (alpha, beta, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Xét hai tam giác vuông $\\Delta AHM$ và $\\Delta AHK$ (vuông tại $H$) có $AH$ chung và $HM = HK$, suy ra $\\Delta AHM = \\Delta AHK$ (hai cạnh góc vuông).\\\\\n'
               'Do đó $\\widehat{AKH} = \\widehat{AMH} = %s^{\\circ}$.\\\\\n'
               'Vì $HK < HN$ nên $K$ nằm giữa $H$ và $N$, suy ra $\\widehat{AKH}$ là góc ngoài tại đỉnh $K$ của $\\Delta AKN$.\\\\\n'
               'Ta có $\\widehat{AKH} = \\widehat{KAN} + \\widehat{ANK} \\Rightarrow \\widehat{KAN} = %s^{\\circ} - %s^{\\circ} = %s^{\\circ}$.'
               % (alpha, alpha, beta, kan))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
