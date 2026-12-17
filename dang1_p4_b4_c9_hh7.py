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

def bt_dang1_p4_b4_c9_hh7(self):
    a = random.randint(3, 6)
    b = random.randint(3, 6)
    am = 3 * a
    bn = 3 * b
    ga = 2 * a
    gb = 2 * b
    max_gc = ga + gb - 1
    # Tìm số tự nhiên CP lớn nhất sao cho 2/3 CP < GA + GB => CP < 3/2 (GA+GB) = 3(a+b)
    max_cp = 3 * (a + b) - 1

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ có ba đường trung tuyến $AM, BN, CP$ đồng quy tại trọng tâm $G$. Trên tia đối của tia $MA$, lấy điểm $E$ sao cho $ME = MG$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta GBM = \\Delta ECM$, từ đó suy ra $EC = GB$ và $EC // BG$.
\\item Biết $AM = %s\\text{ cm}$, $BN = %s\\text{ cm}$. Tính độ dài đoạn thẳng $GE$ và tìm giá trị nguyên lớn nhất của độ dài đường trung tuyến $CP$.
\\end{enumEX}'''
        % (str(am), str(bn))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $M$ là trung điểm của cạnh $BC$ nên $MB = MC$.\\\\
Xét $\\Delta GBM$ và $\\Delta ECM$ có:\\\\
$MG = ME$ (giả thiết), $\\widehat{GMB} = \\widehat{EMC}$ (hai góc đối đỉnh), $MB = MC$ (chứng minh trên).\\\\
Vậy $\\Delta GBM = \\Delta ECM$ (c.g.c).\\\\
Suy ra $EC = GB$ (hai cạnh tương ứng) và $\\widehat{GBM} = \\widehat{ECM}$ (hai góc tương ứng).\\\\
Vì $\\widehat{GBM}$ và $\\widehat{ECM}$ ở vị trí so le trong nên $EC // BG$.
\\item Vì $G$ là trọng tâm của $\\Delta ABC$ nên $GM = \\dfrac{1}{3}AM = \\dfrac{%s}{3} = %s\\text{ cm}$, suy ra $GE = 2GM = %s\\text{ cm}$.\\\\
Tương tự, $EC = GB = \\dfrac{2}{3}BN = \\dfrac{2}{3} \\cdot %s = %s\\text{ cm}$.\\\\
Áp dụng bất đẳng thức tam giác cho $\\Delta GEC$, ta có $GC < GE + EC = %s + %s = %s\\text{ cm}$.\\\\
Mặt khác $GC = \\dfrac{2}{3}CP$ nên $\\dfrac{2}{3}CP < %s \\Rightarrow CP < \\dfrac{3}{2} \\cdot %s = %s\\text{ cm}$.\\\\
Do độ dài đường trung tuyến $CP$ là số nguyên nên giá trị nguyên lớn nhất của $CP$ là $%s\\text{ cm}$.
\\end{enumEX}'''
        % (str(am), str(a), str(ga), str(bn), str(gb), str(ga), str(gb), str(ga + gb), str(ga + gb), str(ga + gb), str(3 * (a + b)), str(max_cp))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
