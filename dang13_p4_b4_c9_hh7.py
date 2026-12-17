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

def bt_dang13_p4_b4_c9_hh7(self):
    k = random.randint(4, 20)
    S = 6 * k
    s_gbc = 2 * k
    s_abm = 3 * k
    s_bgn = 2 * k

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ có ba đường trung tuyến $AM, BN, CP$ đồng quy tại trọng tâm $G$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $S_{\\Delta GBC} = \\dfrac{1}{3}S_{\\Delta ABC}$, từ đó suy ra $S_{\\Delta GAB} = S_{\\Delta GBC} = S_{\\Delta GCA} = \\dfrac{1}{3}S_{\\Delta ABC}$.
\\item Biết diện tích của $\\Delta ABC$ bằng $%s\\text{ cm}^2$. Hãy tính diện tích của các tam giác $GBC, ABM$ và $GBM$.
\\end{enumEX}'''
        % str(S)
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $M$ là trung điểm của cạnh $BC$ nên $BM = MC$. Hai tam giác $GBM$ và $GCM$ có chung chiều cao hạ từ $G$ xuống $BC$ nên $S_{\\Delta GBM} = S_{\\Delta GCM} = \\dfrac{1}{2}S_{\\Delta GBC}$.\\\\
Tương tự, hai tam giác $ABM$ và $ACM$ có chung chiều cao hạ từ $A$ xuống $BC$ nên $S_{\\Delta ABM} = \\dfrac{1}{2}S_{\\Delta ABC}$.\\\\
Lại có $GM = \\dfrac{1}{3}AM$, hai tam giác $GBM$ và $ABM$ có chung chiều cao hạ từ $B$ xuống $AM$ nên $S_{\\Delta GBM} = \\dfrac{1}{3}S_{\\Delta ABM} = \\dfrac{1}{6}S_{\\Delta ABC}$.\\\\
Suy ra $S_{\\Delta GBC} = 2 S_{\\Delta GBM} = \\dfrac{1}{3}S_{\\Delta ABC}$.\\\\
Chứng minh hoàn toàn tương tự ta có $S_{\\Delta GAB} = S_{\\Delta GBC} = S_{\\Delta GCA} = \\dfrac{1}{3}S_{\\Delta ABC}$.
\\item Với $S_{\\Delta ABC} = %s\\text{ cm}^2$, ta có:\\\\
$S_{\\Delta GBC} = \\dfrac{1}{3} \\cdot %s = %s\\text{ cm}^2$;\\\\
$S_{\\Delta ABM} = \\dfrac{1}{2} \\cdot %s = %s\\text{ cm}^2$;\\\\
$S_{\\Delta GBM} = \\dfrac{1}{6} \\cdot %s = %s\\text{ cm}^2$.
\\end{enumEX}'''
        % (str(S), str(S), str(s_gbc), str(S), str(s_abm), str(S), str(k))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
