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

def bt_dang15_p4_b4_c9_hh7(self):
    t = random.randint(1, 3)
    gh = 6 * t
    hb = 8 * t
    gb = 10 * t
    ah = 18 * t
    bc = 16 * t
    bm = 15 * t
    s_gbc = (gh * bc) // 2
    s_kbc = 2 * s_gbc

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ cân tại $A$, hai đường trung tuyến $BM$ và $CN$ cắt nhau tại trọng tâm $G$. Tia $AG$ cắt cạnh $BC$ tại $H$. Gọi $K$ là trung điểm của đoạn thẳng $GA$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $H$ là trung điểm của $BC$, $AH \\perp BC$ và $AK = KG = GH$.
\\item Biết $AH = %s\\text{ cm}$, $BC = %s\\text{ cm}$ và $BM = %s\\text{ cm}$. Hãy tính chu vi $\\Delta GBC$ và tính diện tích hai tam giác $GBC, KBC$.
\\end{enumEX}'''
        % (str(ah), str(bc), str(bm))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $G$ là trọng tâm của $\\Delta ABC$ nên $AG$ nằm trên đường trung tuyến xuất phát từ đỉnh $A$, suy ra giao điểm $H$ của $AG$ và $BC$ chính là trung điểm của $BC$.\\\\
Xét $\\Delta ABH$ và $\\Delta ACH$ có: $AB = AC$ (tam giác cân tại $A$), $HB = HC$, $AH$ chung, nên $\\Delta ABH = \\Delta ACH$ (c.c.c) $\\Rightarrow \\widehat{AHB} = \\widehat{AHC} = 90^\\circ$, hay $AH \\perp BC$.\\\\
Do $G$ là trọng tâm nên $GA = 2GH$. Vì $K$ là trung điểm của $GA$ nên $AK = KG = \\dfrac{1}{2}GA = GH$.
\\item Vì $\\Delta ABC$ cân tại $A$ nên hai trung tuyến $BM$ và $CN$ bằng nhau ($CN = BM = %s\\text{ cm}$), suy ra $GB = GC = \\dfrac{2}{3} \\cdot %s = %s\\text{ cm}$.\\\\
Chu vi $\\Delta GBC$ là $GB + GC + BC = %s + %s + %s = %s\\text{ cm}$.\\\\
Ta có $GH = \\dfrac{1}{3}AH = \\dfrac{%s}{3} = %s\\text{ cm}$, nên $KH = KG + GH = 2GH = %s\\text{ cm}$.\\\\
Vì $AH \\perp BC$ tại $H$ nên $GH$ và $KH$ lần lượt là chiều cao của $\\Delta GBC$ và $\\Delta KBC$ ứng với đáy $BC$. Do đó:\\\\
$S_{\\Delta GBC} = \\dfrac{1}{2} \\cdot GH \\cdot BC = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$;\\\\
$S_{\\Delta KBC} = \\dfrac{1}{2} \\cdot KH \\cdot BC = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$.
\\end{enumEX}'''
        % (str(bm), str(bm), str(gb), str(gb), str(gb), str(bc), str(2 * gb + bc), str(ah), str(gh), str(2 * gh), str(gh), str(bc), str(s_gbc), str(2 * gh), str(bc), str(s_kbc))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
