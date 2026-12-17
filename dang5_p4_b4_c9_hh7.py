# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP


def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def bt_dang5_p4_b4_c9_hh7(self):
    while True:
        b = random.randint(3, 7)
        c = random.randint(3, 7)
        d = random.randint(3, 7)
        if b + c > d and b + d > c and c + d > b:
            break
    bn = 3 * b
    cp = 3 * c
    p_gef = b + c + d

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ có hai đường trung tuyến $BN$ và $CP$ cắt nhau tại trọng tâm $G$. Gọi $E$ và $F$ lần lượt là trung điểm của các đoạn thẳng $GB$ và $GC$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta GEF = \\Delta GNP$, từ đó suy ra $EF = NP$ và $EF // NP$.
\\item Biết $BN = %s\\text{ cm}$, $CP = %s\\text{ cm}$ và $NP = %s\\text{ cm}$. Tính chu vi của $\\Delta GEF$.
\\end{enumEX}'''
        % (str(bn), str(cp), str(d))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $G$ là trọng tâm của $\\Delta ABC$ nên $GN = \\dfrac{1}{2}GB$ và $GP = \\dfrac{1}{2}GC$.\\\\
Vì $E, F$ lần lượt là trung điểm của $GB$ và $GC$ nên $GE = \\dfrac{1}{2}GB$ và $GF = \\dfrac{1}{2}GC$.\\\\
Suy ra $GE = GN$ và $GF = GP$.\\\\
Xét $\\Delta GEF$ và $\\Delta GNP$ có: $GE = GN$, $\\widehat{EGF} = \\widehat{NGP}$ (hai góc đối đỉnh), $GF = GP$.\\\\
Vậy $\\Delta GEF = \\Delta GNP$ (c.g.c). Suy ra $EF = NP$ (hai cạnh tương ứng) và $\\widehat{GEF} = \\widehat{GNP}$ (hai góc tương ứng).\\\\
Vì $\\widehat{GEF}$ và $\\widehat{GNP}$ ở vị trí so le trong nên $EF // NP$.
\\item Ta có $GE = \\dfrac{1}{3}BN = \\dfrac{%s}{3} = %s\\text{ cm}$, $GF = \\dfrac{1}{3}CP = \\dfrac{%s}{3} = %s\\text{ cm}$ và $EF = NP = %s\\text{ cm}$.\\\\
Chu vi $\\Delta GEF$ là $GE + GF + EF = %s + %s + %s = %s\\text{ cm}$.
\\end{enumEX}'''
        % (str(bn), str(b), str(cp), str(c), str(d), str(b), str(c), str(d), str(p_gef))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
