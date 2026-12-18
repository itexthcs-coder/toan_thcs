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

def bt_dang5_p4_b5_c9_hh7(self):
    while True:
        alpha = random.randint(48, 76)
        beta = random.randint(46, 78)
        gamma = 180 - alpha - beta
        if 38 <= gamma <= 80:
            break
    bhc = 180 - alpha
    ahc = 180 - beta
    ahb = 180 - gamma

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ nhọn có ba đường cao $AI, BJ, CK$ cắt nhau tại trực tâm $H$ ($I \\in BC, J \\in AC, K \\in AB$).
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\widehat{HBC} = 90^\\circ - \\widehat{ACB}$, từ đó chứng minh $\\widehat{BHC} + \\widehat{BAC} = 180^\\circ$.
\\item Biết $\\widehat{BAC} = %s^\\circ$ và $\\widehat{ABC} = %s^\\circ$. Hãy tính số đo ba góc $\\widehat{BHC}, \\widehat{AHC}$ và $\\widehat{AHB}$.
\\end{enumEX}'''
        % (str(alpha), str(beta))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $BJ \\perp AC$ tại $J$ nên $\\Delta BJC$ vuông tại $J$, suy ra $\\widehat{HBC} = \\widehat{JBC} = 90^\\circ - \\widehat{ACB}$.\\\\
Tương tự, $\\Delta CKB$ vuông tại $K$ nên $\\widehat{HCB} = 90^\\circ - \\widehat{ABC}$.\\\\
Xét $\\Delta BHC$, ta có $\\widehat{BHC} = 180^\\circ - (\\widehat{HBC} + \\widehat{HCB}) = 180^\\circ - (180^\\circ - \\widehat{ABC} - \\widehat{ACB}) = \\widehat{ABC} + \\widehat{ACB}$.\\\\
Mà $\\widehat{ABC} + \\widehat{ACB} + \\widehat{BAC} = 180^\\circ$ nên $\\widehat{BHC} + \\widehat{BAC} = 180^\\circ$.
\\item Trong $\\Delta ABC$, ta có $\\widehat{ACB} = 180^\\circ - (%s^\\circ + %s^\\circ) = %s^\\circ$.\\\\
Tương tự kết quả ở câu a) cho cả ba góc quanh trực tâm $H$, ta được:
\\begin{itemize}
\\item $\\widehat{BHC} = 180^\\circ - \\widehat{BAC} = 180^\\circ - %s^\\circ = %s^\\circ$.
\\item $\\widehat{AHC} = 180^\\circ - \\widehat{ABC} = 180^\\circ - %s^\\circ = %s^\\circ$.
\\item $\\widehat{AHB} = 180^\\circ - \\widehat{ACB} = 180^\\circ - %s^\\circ = %s^\\circ$.
\\end{itemize}
\\end{enumEX}'''
        % (str(alpha), str(beta), str(gamma), str(alpha), str(bhc), str(beta), str(ahc), str(gamma), str(ahb))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
