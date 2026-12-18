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

def bt_dang2_p4_b5_c9_hh7(self):
    alpha = random.choice([36, 40, 44, 48])
    gB = 90 - alpha // 2
    dbc = gB - alpha
    c = random.randint(8, 16)
    a = random.randint(5, 2 * c - 4)
    p_abc = 2 * c + a
    p_dbc = c + a

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ cân tại $A$ có $\\widehat{BAC} = %s^\\circ$. Đường trung trực của cạnh $AB$ cắt cạnh $AC$ tại điểm $D$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta ABD$ cân tại $D$, từ đó tính số đo góc $\\widehat{DBC}$.
\\item Biết chu vi $\\Delta ABC$ bằng $%s\\text{ cm}$ và chu vi $\\Delta DBC$ bằng $%s\\text{ cm}$. Hãy tính độ dài các cạnh $AB$ và $BC$.
\\end{enumEX}'''
        % (str(alpha), str(p_abc), str(p_dbc))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $D$ nằm trên đường trung trực của cạnh $AB$ nên $DA = DB$, do đó $\\Delta ABD$ cân tại $D$.\\\\
Suy ra $\\widehat{ABD} = \\widehat{DAB} = %s^\\circ$.\\\\
Trong $\\Delta ABC$ cân tại $A$, ta có $\\widehat{ABC} = \\dfrac{180^\\circ - %s^\\circ}{2} = %s^\\circ$.\\\\
Vì $\\widehat{ABD} < \\widehat{ABC}$ ($%s^\\circ < %s^\\circ$) nên tia $BD$ nằm giữa hai tia $BA$ và $BC$, suy ra:\\\\
$\\widehat{DBC} = \\widehat{ABC} - \\widehat{ABD} = %s^\\circ - %s^\\circ = %s^\\circ$.
\\item Chu vi $\\Delta DBC$ là $BD + DC + BC = AD + DC + BC = AC + BC = %s\\text{ cm}$.\\\\
Chu vi $\\Delta ABC$ là $AB + AC + BC = %s\\text{ cm}$.\\\\
Suy ra $AB = P_{\\Delta ABC} - P_{\\Delta DBC} = %s - %s = %s\\text{ cm}$ (và $AC = AB = %s\\text{ cm}$).\\\\
Vậy $BC = P_{\\Delta DBC} - AC = %s - %s = %s\\text{ cm}$.
\\end{enumEX}'''
        % (str(alpha), str(alpha), str(gB), str(alpha), str(gB), str(gB), str(alpha), str(dbc), str(p_dbc), str(p_abc), str(p_abc), str(p_dbc), str(c), str(c), str(p_dbc), str(c), str(a))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
