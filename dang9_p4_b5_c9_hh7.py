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

def bt_dang9_p4_b5_c9_hh7(self):
    k = random.randint(2, 6)
    m = 3 * k
    h = 4 * k
    c = 5 * k
    bc = 6 * k
    P = 2 * c + bc
    S = m * h

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ có đường trung tuyến $AM$ ($M \\in BC$) đồng thời là đường phân giác xuất phát từ đỉnh $A$. Trên tia đối của tia $MA$, lấy điểm $E$ sao cho $ME = MA$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta ABM = \\Delta ECM$ (c.g.c), từ đó chứng minh $\\Delta ABC$ cân tại $A$.
\\item Chứng minh $AM$ cũng là đường cao và đường trung trực của cạnh $BC$. Biết $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$ và $AM = %s\\text{ cm}$, hãy tính chu vi và diện tích của $\\Delta ABC$.
\\end{enumEX}'''
        % (str(c), str(bc), str(h))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Xét $\\Delta ABM$ và $\\Delta ECM$ có: $MB = MC$ ($M$ là trung điểm $BC$), $\\widehat{AMB} = \\widehat{EMC}$ (hai góc đối đỉnh), $MA = ME$ (giả thiết).\\\\
Suy ra $\\Delta ABM = \\Delta ECM$ (c.g.c), suy ra $AB = EC$ và $\\widehat{BAM} = \\widehat{CEM}$.\\\\
Mặt khác $\\widehat{BAM} = \\widehat{CAM}$ ($AM$ là phân giác $\\widehat{BAC}$) nên $\\widehat{CEM} = \\widehat{CAM}$, suy ra $\\Delta CAE$ cân tại $C \\Rightarrow CA = CE$.\\\\
Từ $AB = CE$ và $CA = CE$ suy ra $AB = AC$, vậy $\\Delta ABC$ cân tại $A$.
\\item Xét $\\Delta ABM$ và $\\Delta ACM$ có $AB = AC$, $MB = MC$, $AM$ chung $\\Rightarrow \\Delta ABM = \\Delta ACM$ (c.c.c) $\\Rightarrow \\widehat{AMB} = \\widehat{AMC} = 90^\\circ$, nên $AM \\perp BC$ tại trung điểm $M$, tức $AM$ vừa là đường cao vừa là đường trung trực của $BC$.\\\\
Chu vi $\\Delta ABC$ là $AB + AC + BC = %s + %s + %s = %s\\text{ cm}$.\\\\
Diện tích $\\Delta ABC$ là $S_{\\Delta ABC} = \\dfrac{1}{2} AM \\cdot BC = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$.
\\end{enumEX}'''
        % (str(c), str(c), str(bc), str(P), str(h), str(bc), str(S))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
