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

def bt_dang13_p4_b5_c9_hh7(self):
    c = random.randint(6, 13)
    b = random.randint(c + 2, c + 8)
    if (b + c) % 2 != 0:
        b += 1
    k = (b + c) // 2

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$ và $AC = %s\\text{ cm}$. Gọi $AI$ là đường cao và $AM$ là đường trung tuyến xuất phát từ đỉnh $A$ ($I, M \\in BC$). Trên tia đối của tia $MA$, lấy điểm $D$ sao cho $MD = MA$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta ABM = \\Delta DCM$ (c.g.c) và từ đó chứng minh $AM < \\dfrac{AB + AC}{2}$.
\\item Giải thích vì sao $AI < AM$ và chứng minh độ dài đường cao $AI$ luôn nhỏ hơn $%s\\text{ cm}$, từ đó suy ra $AI$ không thể bằng $%s\\text{ cm}$.
\\end{enumEX}'''
        % (str(c), str(b), str(k), str(k))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $M$ là trung điểm của cạnh $BC$ nên $MB = MC$.\\\\
Xét $\\Delta ABM$ và $\\Delta DCM$ có: $MB = MC$, $\\widehat{AMB} = \\widehat{DMC}$ (đối đỉnh), $MA = MD$ (giả thiết), suy ra $\\Delta ABM = \\Delta DCM$ (c.g.c), nên $DC = AB$.\\\\
Trong $\\Delta ACD$, áp dụng bất đẳng thức tam giác ta có $AD < AC + DC = AC + AB$.\\\\
Mà $AD = 2AM$ nên $2AM < AB + AC \\Rightarrow AM < \\dfrac{AB + AC}{2}$.
\\item Vì $AB = %s\\text{ cm} \\neq AC = %s\\text{ cm}$ nên chân đường cao $I$ không trùng với trung điểm $M$ của $BC$.\\\\
Xét $\\Delta AIM$ vuông tại $I$, cạnh huyền $AM$ lớn hơn cạnh góc vuông $AI$, tức là $AI < AM$.\\\\
Kết hợp với câu a), ta có $AI < AM < \\dfrac{%s + %s}{2} = %s\\text{ cm}$.\\\\
Vì $AI < %s\\text{ cm}$ nên độ dài $AI$ luôn nhỏ hơn hẳn $%s\\text{ cm}$ và không thể bằng $%s\\text{ cm}$.
\\end{enumEX}'''
        % (str(c), str(b), str(c), str(b), str(k), str(k), str(k), str(k))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
