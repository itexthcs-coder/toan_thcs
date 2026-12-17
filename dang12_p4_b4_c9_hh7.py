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

def bt_dang12_p4_b4_c9_hh7(self):
    m = random.randint(6, 15)
    d = random.randint(1, m - 2)
    bc = 2 * m
    bd = m - d
    dc = m + d

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ có ba góc nhọn và $AB < AC$. Gọi $AD$ là đường phân giác và $AM$ là đường trung tuyến xuất phát từ đỉnh $A$ ($D, M \\in BC$). Trên cạnh $AC$, lấy điểm $E$ sao cho $AE = AB$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta ABD = \\Delta AED$, từ đó chứng minh $BD < DC$ và $D$ nằm giữa $B$ và $M$.
\\item Biết cạnh $BC = %s\\text{ cm}$ và độ dài đoạn thẳng $DM = %s\\text{ cm}$. Tính độ dài hai đoạn thẳng $BD$ và $DC$.
\\end{enumEX}'''
        % (str(bc), str(d))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Xét $\\Delta ABD$ và $\\Delta AED$ có: $AB = AE$, $\\widehat{BAD} = \\widehat{EAD}$ (vì $AD$ là phân giác $\\widehat{BAC}$), $AD$ chung.\\\\
Suy ra $\\Delta ABD = \\Delta AED$ (c.g.c), do đó $BD = ED$ và $\\widehat{ABD} = \\widehat{AED}$.\\\\
Vì $\\Delta ABC$ nhọn nên $\\widehat{ABD} < 90^\\circ$, suy ra $\\widehat{AED} < 90^\\circ$.\\\\
Mà $\\widehat{AED} + \\widehat{CED} = 180^\\circ$ nên $\\widehat{CED} > 90^\\circ$ là góc tù, tức là góc lớn nhất trong $\\Delta CED$.\\\\
Theo quan hệ giữa góc và cạnh đối diện trong $\\Delta CED$, ta có $DC > ED$, suy ra $DC > BD$.\\\\
Ta có $2BD < BD + DC = BC \\Rightarrow BD < \\dfrac{BC}{2} = BM$. Vì hai điểm $D, M$ cùng nằm trên đoạn thẳng $BC$ mà $BD < BM$ nên điểm $D$ nằm giữa $B$ và $M$.
\\item Vì $M$ là trung điểm của $BC$ nên $BM = \\dfrac{BC}{2} = \\dfrac{%s}{2} = %s\\text{ cm}$.\\\\
Do $D$ nằm giữa $B$ và $M$ nên $BD = BM - DM = %s - %s = %s\\text{ cm}$.\\\\
Độ dài đoạn thẳng $DC = BC - BD = %s - %s = %s\\text{ cm}$.
\\end{enumEX}'''
        % (str(bc), str(m), str(m), str(d), str(bd), str(bc), str(bd), str(dc))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
