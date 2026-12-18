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

def bt_dang12_p4_b5_c9_hh7(self):
    h = random.randint(2, 8)
    ai = 3 * h
    ha = 2 * h
    sum_vert = 3 * ha
    sum_side = 3 * h
    total = 9 * h

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ đều có ba đường cao $AI, BJ, CK$ cắt nhau tại trực tâm $H$ ($I \\in BC, J \\in AC, K \\in AB$).
\\begin{enumEX}[a)]{1}
\\item Chứng minh $H$ cũng là trọng tâm, giao điểm ba đường trung trực và giao điểm ba đường phân giác của $\\Delta ABC$.
\\item Biết độ dài đường cao $AI = %s\\text{ cm}$. Hãy tính độ dài các đoạn thẳng $HA, HB, HC$ và $HI, HJ, HK$, đồng thời tính tổng $HA + HB + HC + HI + HJ + HK$.
\\end{enumEX}'''
        % str(ai)
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $\\Delta ABC$ đều nên $AB = AC = BC$. Xét $\\Delta ABI$ và $\\Delta ACI$ (vuông tại $I$) có $AI$ chung, $AB = AC$ nên $\\Delta ABI = \\Delta ACI$ (cạnh huyền -- cạnh góc vuông).\\\\
Suy ra $IB = IC$ và $\\widehat{BAI} = \\widehat{CAI}$, tức $AI$ đồng thời là đường cao, đường trung tuyến, đường trung trực và đường phân giác xuất phát từ $A$.\\\\
Chứng minh tương tự cho $BJ$ và $CK$, ta suy ra giao điểm $H$ của ba đường cao đồng thời là trọng tâm, giao điểm ba đường trung trực và giao điểm ba đường phân giác của $\\Delta ABC$.
\\item Vì $H$ là trọng tâm và ba đường cao của tam giác đều bằng nhau ($AI = BJ = CK = %s\\text{ cm}$), ta có:\\\\
$HA = HB = HC = \\dfrac{2}{3} \\cdot %s = %s\\text{ cm}$;\\\\
$HI = HJ = HK = \\dfrac{1}{3} \\cdot %s = %s\\text{ cm}$.\\\\
Do đó $HA + HB + HC + HI + HJ + HK = 3 \\cdot %s + 3 \\cdot %s = %s + %s = %s\\text{ cm}$.
\\end{enumEX}'''
        % (str(ai), str(ai), str(ha), str(ai), str(h), str(ha), str(h), str(sum_vert), str(sum_side), str(total))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
