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

def bt_dang7_p4_b4_c9_hh7(self):
    r_val = random.choice([2.0, 2.5, 3.0, 3.5, 4.0])
    min_hp = int(math.ceil(6 * r_val))
    half_p = random.randint(min_hp + 2, min_hp + 10)
    if abs(r_val - int(r_val)) > 1e-6 and half_p % 2 != 0:
        half_p += 1
    P = 2 * half_p
    S = int(round(half_p * r_val))
    r_s = fmt_num(r_val)

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ có hai đường phân giác $BD$ và $CE$ ($D \\in AC, E \\in AB$) cắt nhau tại $I$. Kẻ $IH \\perp BC$, $IK \\perp AC$, $IL \\perp AB$ ($H \\in BC$, $K \\in AC$, $L \\in AB$).
\\begin{enumEX}[a)]{1}
\\item Chứng minh $IH = IK = IL$, từ đó suy ra $AI$ là tia phân giác của $\\widehat{BAC}$.
\\item Biết chu vi của $\\Delta ABC$ bằng $%s\\text{ cm}$ và diện tích $\\Delta ABC$ bằng $%s\\text{ cm}^2$. Hãy tính độ dài đoạn thẳng $IH$ và khoảng cách từ $I$ đến cạnh $AB$.
\\end{enumEX}'''
        % (str(P), str(S))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $I$ nằm trên tia phân giác của $\\widehat{ABC}$ và $IH \\perp BC, IL \\perp AB$ nên theo tính chất tia phân giác của một góc, ta có $IH = IL$.\\\\
Tương tự, vì $I$ nằm trên tia phân giác của $\\widehat{ACB}$ và $IH \\perp BC, IK \\perp AC$ nên $IH = IK$.\\\\
Suy ra $IH = IK = IL$. Vì $IK = IL$ với $IK \\perp AC, IL \\perp AB$ nên theo định lí đảo về tia phân giác, điểm $I$ nằm trên tia phân giác của $\\widehat{BAC}$, tức là $AI$ là tia phân giác của $\\widehat{BAC}$.
\\item Chia $\\Delta ABC$ thành ba tam giác $IAB, IBC, ICA$. Đặt $IH = IK = IL = r\\text{ (cm)}$.\\\\
Ta có $S_{\\Delta ABC} = S_{\\Delta IAB} + S_{\\Delta IBC} + S_{\\Delta ICA} = \\dfrac{1}{2}r \\cdot AB + \\dfrac{1}{2}r \\cdot BC + \\dfrac{1}{2}r \\cdot CA = \\dfrac{1}{2}r(AB + BC + CA)$.\\\\
Thay số: $%s = \\dfrac{1}{2} \\cdot r \\cdot %s = %s \\cdot r \\Rightarrow r = \\dfrac{%s}{%s} = %s\\text{ cm}$.\\\\
Vậy $IH = %s\\text{ cm}$ và khoảng cách từ $I$ đến cạnh $AB$ là $IL = %s\\text{ cm}$.
\\end{enumEX}'''
        % (str(S), str(P), str(half_p), str(S), str(half_p), r_s, r_s, r_s)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
