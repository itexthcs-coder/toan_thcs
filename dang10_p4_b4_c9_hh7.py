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

def bt_dang10_p4_b4_c9_hh7(self):
    alpha = random.choice([32, 36, 40, 44, 48, 52, 72, 76, 80, 84])
    gB = 90 - alpha // 2
    gIBC = gB // 2
    gEDC = 90 + alpha // 2

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ cân tại $A$ có $\\widehat{BAC} = %s^\\circ$. Hai đường phân giác $BD$ và $CE$ ($D \\in AC, E \\in AB$) cắt nhau tại $I$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta BCD = \\Delta CBE$, từ đó suy ra $BD = CE$ và $ID = IE$.
\\item Chứng minh $DE // BC$ và tính số đo góc $\\widehat{EDC}$.
\\end{enumEX}'''
        % str(alpha)
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $\\Delta ABC$ cân tại $A$ nên $\\widehat{ABC} = \\widehat{ACB}$. Vì $BD, CE$ lần lượt là tia phân giác của $\\widehat{ABC}$ và $\\widehat{ACB}$ nên $\\widehat{DBC} = \\widehat{ECB} = \\dfrac{1}{2}\\widehat{ABC}$.\\\\
Xét $\\Delta BCD$ và $\\Delta CBE$ có: $\\widehat{DCB} = \\widehat{EBC}$, $BC$ chung, $\\widehat{DBC} = \\widehat{ECB}$.\\\\
Suy ra $\\Delta BCD = \\Delta CBE$ (g.c.g) $\\Rightarrow BD = CE$ và $BE = CD$.\\\\
Trong $\\Delta IBC$ có $\\widehat{IBC} = \\widehat{ICB}$ nên $\\Delta IBC$ cân tại $I \\Rightarrow IB = IC$.\\\\
Mà $BD = CE$ nên $BD - IB = CE - IC$, tức là $ID = IE$.
\\item Vì $AB = AC$ và $BE = CD$ nên $AB - BE = AC - CD$, suy ra $AE = AD$.\\\\
Do đó $\\Delta AED$ cân tại $A$, suy ra $\\widehat{AED} = \\dfrac{180^\\circ - \\widehat{BAC}}{2} = \\widehat{ABC}$.\\\\
Vì $\\widehat{AED}$ và $\\widehat{ABC}$ là hai góc đồng vị bằng nhau nên $DE // BC$.\\\\
Ta có $\\widehat{ACB} = \\dfrac{180^\\circ - %s^\\circ}{2} = %s^\\circ$. Vì $DE // BC$ nên $\\widehat{EDC} + \\widehat{ACB} = 180^\\circ$ (hai góc trong cùng phía bù nhau), suy ra $\\widehat{EDC} = 180^\\circ - %s^\\circ = %s^\\circ$.
\\end{enumEX}'''
        % (str(alpha), str(gB), str(gB), str(gEDC))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
