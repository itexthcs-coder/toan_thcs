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

def bt_dang11_p4_b4_c9_hh7(self):
    h = random.randint(3, 9)
    am = 3 * h
    ga = 2 * h

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ đều có ba đường trung tuyến $AM, BN, CP$ đồng quy tại trọng tâm $G$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $AM \\perp BC$ và chứng minh điểm $G$ cũng chính là giao điểm của ba đường phân giác trong $\\Delta ABC$.
\\item Biết độ dài đường trung tuyến $AM = %s\\text{ cm}$. Hãy tính độ dài $GA, GM$, khoảng cách từ $G$ tới ba cạnh của $\\Delta ABC$ và tính số đo góc $\\widehat{BGC}$.
\\end{enumEX}'''
        % str(am)
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Xét $\\Delta ABM$ và $\\Delta ACM$ có: $AB = AC$ (vì $\\Delta ABC$ đều), $MB = MC$, $AM$ chung, suy ra $\\Delta ABM = \\Delta ACM$ (c.c.c).\\\\
Do đó $\\widehat{AMB} = \\widehat{AMC} = 90^\\circ$ (nên $AM \\perp BC$) và $\\widehat{BAM} = \\widehat{CAM}$, tức là $AM$ là đường phân giác của $\\widehat{BAC}$.\\\\
Chứng minh tương tự, các đường trung tuyến $BN, CP$ cũng đồng thời là các đường phân giác của $\\widehat{ABC}$ và $\\widehat{ACB}$.\\\\
Vì vậy giao điểm $G$ của ba đường trung tuyến cũng chính là giao điểm của ba đường phân giác trong $\\Delta ABC$.
\\item Vì $G$ là trọng tâm nên $GA = \\dfrac{2}{3}AM = \\dfrac{2}{3} \\cdot %s = %s\\text{ cm}$ và $GM = \\dfrac{1}{3}AM = %s\\text{ cm}$.\\\\
Vì $AM \\perp BC$ tại $M$ nên khoảng cách từ $G$ đến cạnh $BC$ chính là $GM = %s\\text{ cm}$. Mà $G$ cũng là giao điểm ba đường phân giác nên $G$ cách đều ba cạnh $AB, BC, CA$ một khoảng bằng $%s\\text{ cm}$.\\\\
Vì $GB, GC$ là phân giác của hai góc $60^\\circ$ của tam giác đều nên $\\widehat{GBC} = \\widehat{GCB} = 30^\\circ$.\\\\
Trong $\\Delta GBC$, ta có $\\widehat{BGC} = 180^\\circ - (30^\\circ + 30^\\circ) = 120^\\circ$.
\\end{enumEX}'''
        % (str(am), str(ga), str(h), str(h), str(h))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
