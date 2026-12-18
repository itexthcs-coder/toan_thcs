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

def bt_dang7_p4_b5_c9_hh7(self):
    alpha = random.randint(50, 80)
    bhc = 180 - alpha

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ nhọn không vuông có trực tâm $H$ và $\\widehat{BAC} = %s^\\circ$.
\\begin{enumEX}[a)]{1}
\\item Hãy tìm và chứng minh trực tâm của các tam giác $HBC, HCA$ và $HAB$.
\\item Tính số đo góc $\\widehat{BHC}$ và cho biết trực tâm của $\\Delta HBC$ nằm bên trong hay bên ngoài $\\Delta HBC$? Giải thích vì sao.
\\end{enumEX}'''
        % str(alpha)
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $H$ là trực tâm của $\\Delta ABC$ không vuông nên $H$ khác $A, B, C$ và các đường thẳng chứa đường cao thỏa mãn $HA \\perp BC$, $HB \\perp AC$, $HC \\perp AB$.\\\\
Trong $\\Delta HBC$, đường thẳng qua $H$ vuông góc $BC$ là $HA$, đường thẳng qua $B$ vuông góc $HC$ là $BA$ và đường thẳng qua $C$ vuông góc $HB$ là $CA$. Ba đường cao này cắt nhau tại $A$ nên trực tâm của $\\Delta HBC$ là điểm $A$.\\\\
Chứng minh hoàn toàn tương tự, trực tâm của $\\Delta HCA$ là điểm $B$ và trực tâm của $\\Delta HAB$ là điểm $C$.
\\item Tương tự tính chất trực tâm trong tam giác nhọn, ta có $\\widehat{BHC} = 180^\\circ - \\widehat{BAC} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
Vì $\\widehat{BHC} = %s^\\circ > 90^\\circ$ nên $\\Delta HBC$ là tam giác tù tại đỉnh $H$, do đó trực tâm $A$ của $\\Delta HBC$ nằm bên ngoài $\\Delta HBC$.
\\end{enumEX}'''
        % (str(alpha), str(bhc), str(bhc))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
