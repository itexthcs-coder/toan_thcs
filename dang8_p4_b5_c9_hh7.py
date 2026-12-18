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

def bt_dang8_p4_b5_c9_hh7(self):
    t = random.choice([2, 4, 6])
    ck = 3 * t
    bk = 4 * t
    bc = 5 * t
    ab = t
    s_bck = (bk * ck) // 2
    s_ack = (ck * ck) // 2
    s_abc = s_bck - s_ack

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ có $\\widehat{BAC} = 135^\\circ$, ba đường cao $AI, BJ, CK$ cắt nhau tại trực tâm $H$ ($I \\in BC$, $J$ thuộc đường thẳng $AC$, $K$ thuộc đường thẳng $AB$).
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta AKC$ vuông cân tại $K$ và chứng minh $\\Delta HAK = \\Delta BCK$.
\\item Biết $CK = %s\\text{ cm}$, $BK = %s\\text{ cm}$ và $BC = %s\\text{ cm}$. Hãy tính độ dài các đoạn thẳng $AK, HK, AH, AB$ và diện tích $\\Delta ABC$.
\\end{enumEX}'''
        % (str(ck), str(bk), str(bc))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $\\widehat{KAC}$ và $\\widehat{CAB}$ là hai góc kề bù nên $\\widehat{KAC} = 180^\\circ - 135^\\circ = 45^\\circ$.\\\\
Xét $\\Delta AKC$ vuông tại $K$ có $\\widehat{KAC} = 45^\\circ$ nên $\\widehat{KCA} = 45^\\circ$, suy ra $\\Delta AKC$ vuông cân tại $K$ và $AK = CK$.\\\\
Xét hai tam giác vuông $\\Delta AHK$ (vuông tại $K$) và $\\Delta HIC$ (vuông tại $I$) có $\\widehat{AHK} = \\widehat{IHC}$ (đối đỉnh), suy ra $\\widehat{HAK} = \\widehat{HCB}$ (cùng phụ với hai góc bằng nhau).\\\\
Xét $\\Delta HAK$ và $\\Delta BCK$ có: $\\widehat{AKH} = \\widehat{CKB} = 90^\\circ$, $AK = CK$, $\\widehat{HAK} = \\widehat{BCK}$, nên $\\Delta HAK = \\Delta BCK$ (g.c.g).
\\item Vì $\\Delta AKC$ vuông cân tại $K$ nên $AK = CK = %s\\text{ cm}$.\\\\
Từ $\\Delta HAK = \\Delta BCK$ suy ra $HK = BK = %s\\text{ cm}$ và $AH = BC = %s\\text{ cm}$.\\\\
Vì $\\widehat{BAC} = 135^\\circ$ là góc tù nên $A$ nằm giữa $B$ và $K$, do đó $AB = BK - AK = %s - %s = %s\\text{ cm}$.\\\\
Diện tích $\\Delta ABC$ là $S_{\\Delta ABC} = S_{\\Delta BCK} - S_{\\Delta ACK} = \\dfrac{1}{2} \\cdot %s \\cdot %s - \\dfrac{1}{2} \\cdot %s \\cdot %s = %s - %s = %s\\text{ cm}^2$.
\\end{enumEX}'''
        % (str(ck), str(bk), str(bc), str(bk), str(ck), str(ab), str(bk), str(ck), str(ck), str(ck), str(s_bck), str(s_ack), str(s_abc))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
