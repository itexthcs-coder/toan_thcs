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

def bt_dang9_p4_b4_c9_hh7(self):
    m = random.randrange(104, 146, 2)
    gB = 180 - m
    gA = 2 * m - 180
    aib = 180 - (gA // 2 + gB // 2)

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ cân tại $A$, gọi $M$ là trung điểm của cạnh $BC$ và $I$ là giao điểm các đường phân giác của $\\widehat{ABC}$ và $\\widehat{ACB}$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh ba điểm $A, I, M$ thẳng hàng.
\\item Biết $\\widehat{BIC} = %s^\\circ$. Hãy tính số đo ba góc của $\\Delta ABC$ và tính số đo góc $\\widehat{AIB}$.
\\end{enumEX}'''
        % str(m)
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Xét $\\Delta ABM$ và $\\Delta ACM$ có: $AB = AC$ (vì $\\Delta ABC$ cân tại $A$), $MB = MC$ (vì $M$ là trung điểm $BC$), $AM$ chung.\\\\
Suy ra $\\Delta ABM = \\Delta ACM$ (c.c.c) $\\Rightarrow \\widehat{BAM} = \\widehat{CAM}$, do đó $AM$ là tia phân giác của $\\widehat{BAC}$.\\\\
Vì ba đường phân giác của $\\Delta ABC$ cùng đi qua một điểm nên giao điểm $I$ của hai tia phân giác góc $B$ và góc $C$ cũng phải nằm trên đường phân giác xuất phát từ $A$, tức là $I$ nằm trên đoạn thẳng $AM$. Vậy ba điểm $A, I, M$ thẳng hàng.
\\item Vì $\\Delta ABC$ cân tại $A$ nên $\\widehat{ABC} = \\widehat{ACB}$, suy ra $\\widehat{IBC} = \\widehat{ICB}$.\\\\
Trong $\\Delta IBC$, ta có $\\widehat{IBC} = \\widehat{ICB} = \\dfrac{180^\\circ - \\widehat{BIC}}{2} = \\dfrac{180^\\circ - %s^\\circ}{2} = %s^\\circ$.\\\\
Do đó $\\widehat{ABC} = \\widehat{ACB} = 2 \\cdot %s^\\circ = %s^\\circ$, và $\\widehat{BAC} = 180^\\circ - 2 \\cdot %s^\\circ = %s^\\circ$.\\\\
Ta có $\\widehat{IAB} = \\dfrac{1}{2}\\widehat{BAC} = %s^\\circ$ và $\\widehat{IBA} = \\dfrac{1}{2}\\widehat{ABC} = %s^\\circ$.\\\\
Suy ra $\\widehat{AIB} = 180^\\circ - (%s^\\circ + %s^\\circ) = %s^\\circ$.
\\end{enumEX}'''
        % (str(m), str(gB // 2), str(gB // 2), str(gB), str(gB), str(gA), str(gA // 2), str(gB // 2), str(gA // 2), str(gB // 2), str(aib))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
