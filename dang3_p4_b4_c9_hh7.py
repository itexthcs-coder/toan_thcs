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

def bt_dang3_p4_b4_c9_hh7(self):
    a = random.randint(3, 7)
    b = random.randint(3, 8)
    ga = 2 * a
    bm = 3 * b
    am = 3 * a
    tot = am + bm

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ có hai đường trung tuyến $BM$ và $CN$ bằng nhau, cắt nhau tại trọng tâm $G$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $GB = GC$, $GM = GN$ và chứng minh $\\Delta GBN = \\Delta GCM$.
\\item Chứng minh $\\Delta ABC$ cân tại $A$. Biết $AG = %s\\text{ cm}$ và $BM = %s\\text{ cm}$, hãy tính tổng độ dài $AM + CN$.
\\end{enumEX}'''
        % (str(ga), str(bm))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $G$ là trọng tâm của $\\Delta ABC$ nên $GB = \\dfrac{2}{3}BM$, $GM = \\dfrac{1}{3}BM$, $GC = \\dfrac{2}{3}CN$, $GN = \\dfrac{1}{3}CN$.\\\\
Vì $BM = CN$ nên $GB = GC$ và $GM = GN$.\\\\
Xét $\\Delta GBN$ và $\\Delta GCM$ có: $GB = GC$, $\\widehat{BGN} = \\widehat{CGM}$ (hai góc đối đỉnh), $GN = GM$.\\\\
Vậy $\\Delta GBN = \\Delta GCM$ (c.g.c).
\\item Từ $\\Delta GBN = \\Delta GCM$ suy ra $BN = CM$ (hai cạnh tương ứng).\\\\
Vì $N, M$ lần lượt là trung điểm của $AB$ và $AC$ nên $AB = 2BN$ và $AC = 2CM$, suy ra $AB = AC$. Vậy $\\Delta ABC$ cân tại $A$.\\\\
Ta có $AM = \\dfrac{3}{2}AG = \\dfrac{3}{2} \\cdot %s = %s\\text{ cm}$ và $CN = BM = %s\\text{ cm}$.\\\\
Vậy tổng $AM + CN = %s + %s = %s\\text{ cm}$.
\\end{enumEX}'''
        % (str(ga), str(am), str(bm), str(am), str(bm), str(tot))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
