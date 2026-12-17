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

def bt_dang2_p4_b4_c9_hh7(self):
    m = random.randint(4, 9)
    k = random.randint(2, 2 * m - 1)
    bm = 3 * m
    bc = 2 * k
    gb = 2 * m
    p_gbc = 4 * m + bc

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ cân tại $A$ có hai đường trung tuyến $BM$ và $CN$ cắt nhau tại trọng tâm $G$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta ABM = \\Delta ACN$, từ đó suy ra $BM = CN$ và $GB = GC$.
\\item Chứng minh $AG$ là đường phân giác của $\\widehat{BAC}$ và $AG \\perp BC$. Biết $BM = %s\\text{ cm}$ và $BC = %s\\text{ cm}$, hãy tính chu vi $\\Delta GBC$.
\\end{enumEX}'''
        % (str(bm), str(bc))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $\\Delta ABC$ cân tại $A$ nên $AB = AC$. Vì $M, N$ lần lượt là trung điểm của $AC, AB$ nên $AM = \\dfrac{1}{2}AC$ và $AN = \\dfrac{1}{2}AB$, suy ra $AM = AN$.\\\\
Xét $\\Delta ABM$ và $\\Delta ACN$ có: $AB = AC$, $\\widehat{A}$ chung, $AM = AN$.\\\\
Vậy $\\Delta ABM = \\Delta ACN$ (c.g.c), suy ra $BM = CN$ (hai cạnh tương ứng).\\\\
Vì $G$ là trọng tâm của $\\Delta ABC$ nên $GB = \\dfrac{2}{3}BM$ và $GC = \\dfrac{2}{3}CN$. Do $BM = CN$ nên $GB = GC$.
\\item Gọi $P$ là giao điểm của tia $AG$ với cạnh $BC$. Vì $G$ là trọng tâm nên $AP$ là đường trung tuyến ứng với cạnh $BC$, suy ra $PB = PC$.\\\\
Xét $\\Delta ABP$ và $\\Delta ACP$ có: $AB = AC$, $PB = PC$, $AP$ chung, nên $\\Delta ABP = \\Delta ACP$ (c.c.c).\\\\
Suy ra $\\widehat{BAP} = \\widehat{CAP}$ (nên $AG$ là phân giác của $\\widehat{BAC}$) và $\\widehat{APB} = \\widehat{APC}$. Mà $\\widehat{APB} + \\widehat{APC} = 180^\\circ$ nên $\\widehat{APB} = 90^\\circ$, tức là $AG \\perp BC$.\\\\
Ta có $GB = GC = \\dfrac{2}{3} \\cdot %s = %s\\text{ cm}$. Chu vi $\\Delta GBC$ là $GB + GC + BC = %s + %s + %s = %s\\text{ cm}$.
\\end{enumEX}'''
        % (str(bm), str(gb), str(gb), str(gb), str(bc), str(p_gbc))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
