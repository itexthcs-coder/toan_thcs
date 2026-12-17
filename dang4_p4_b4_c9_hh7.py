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

def bt_dang4_p4_b4_c9_hh7(self):
    k = random.randint(4, 12)
    P = 4 * k
    lower = 3 * k

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ có ba đường trung tuyến $AM, BN, CP$ đồng quy tại trọng tâm $G$.
\\begin{enumEX}[a)]{1}
\\item Áp dụng bất đẳng thức tam giác cho các tam giác $GAB, GBC, GCA$, hãy chứng minh $AM + BN + CP > \\dfrac{3}{4}(AB + BC + CA)$.
\\item Biết chu vi $\\Delta ABC$ bằng $%s\\text{ cm}$. Bằng cách kéo dài $AM$ một đoạn $MD = MA$, hãy chứng minh $AM < \\dfrac{AB + AC}{2}$ và suy ra khoảng giá trị nguyên có thể có của tổng $AM + BN + CP$ nằm giữa hai số nào (lớn hơn bao nhiêu và nhỏ hơn bao nhiêu)?
\\end{enumEX}'''
        % str(P)
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Xét $\\Delta GAB, \\Delta GBC, \\Delta GCA$, theo bất đẳng thức tam giác ta có:\\\\
$GA + GB > AB$, $GB + GC > BC$, $GC + GA > CA$.\\\\
Cộng vế theo vế ba bất đẳng thức trên ta được: $2(GA + GB + GC) > AB + BC + CA$.\\\\
Vì $G$ là trọng tâm nên $GA = \\dfrac{2}{3}AM$, $GB = \\dfrac{2}{3}BN$, $GC = \\dfrac{2}{3}CP$.\\\\
Thay vào bất đẳng thức trên: $2 \\cdot \\dfrac{2}{3}(AM + BN + CP) > AB + BC + CA$, suy ra $AM + BN + CP > \\dfrac{3}{4}(AB + BC + CA)$.
\\item Trên tia đối của tia $MA$, lấy điểm $D$ sao cho $MD = MA$. Xét $\\Delta ABM$ và $\\Delta DCM$ có $MB = MC$, $\\widehat{AMB} = \\widehat{DMC}$ (đối đỉnh), $MA = MD$, suy ra $\\Delta ABM = \\Delta DCM$ (c.g.c) $\\Rightarrow DC = AB$.\\\\
Trong $\\Delta ACD$, ta có $AD < AC + DC = AC + AB$. Mà $AD = 2AM$ nên $2AM < AB + AC \\Rightarrow AM < \\dfrac{AB + AC}{2}$.\\\\
Tương tự: $BN < \\dfrac{BA + BC}{2}$ và $CP < \\dfrac{CA + CB}{2}$. Cộng ba bất đẳng thức lại ta được $AM + BN + CP < AB + BC + CA = %s\\text{ cm}$.\\\\
Kết hợp với câu a), với $AB + BC + CA = %s\\text{ cm}$ ta có $\\dfrac{3}{4} \\cdot %s = %s < AM + BN + CP < %s\\text{ cm}$.
\\end{enumEX}'''
        % (str(P), str(P), str(P), str(lower), str(P))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
