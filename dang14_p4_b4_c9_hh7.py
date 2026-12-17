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

def bt_dang14_p4_b4_c9_hh7(self):
    gamma = random.randrange(20, 44, 2)
    gB = 90 - gamma
    bid = 45 + gB // 2

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ vuông tại $A$ ($AB < AC$). Tia phân giác của góc $\\widehat{ABC}$ cắt cạnh $AC$ tại $D$. Kẻ $DE \\perp BC$ tại $E$. Gọi $I$ là giao điểm của ba đường phân giác trong $\\Delta ABC$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta ABD = \\Delta EBD$, từ đó suy ra $BA = BE$ và $BD$ là đường trung trực của đoạn thẳng $AE$.
\\item Chứng minh số đo góc $\\widehat{BIC}$ luôn bằng $135^\\circ$ không phụ thuộc vào số đo các góc nhọn của $\\Delta ABC$. Biết $\\widehat{ACB} = %s^\\circ$, hãy tính số đo các góc $\\widehat{EDC}$ và $\\widehat{BID}$.
\\end{enumEX}'''
        % str(gamma)
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Xét hai tam giác vuông $\\Delta ABD$ (vuông tại $A$) và $\\Delta EBD$ (vuông tại $E$) có: $BD$ là cạnh huyền chung, $\\widehat{ABD} = \\widehat{EBD}$ (vì $BD$ là tia phân giác $\\widehat{ABC}$).\\\\
Suy ra $\\Delta ABD = \\Delta EBD$ (cạnh huyền -- góc nhọn), suy ra $BA = BE$ và $DA = DE$.\\\\
Vì $BA = BE$ và $DA = DE$ nên hai điểm $B$ và $D$ cùng cách đều hai đầu mút $A$ và $E$. Do đó $BD$ là đường trung trực của đoạn thẳng $AE$.
\\item Trong $\\Delta ABC$ vuông tại $A$, ta có $\\widehat{ABC} + \\widehat{ACB} = 90^\\circ$.\\\\
Vì $BI, CI$ là các tia phân giác của $\\widehat{ABC}$ và $\\widehat{ACB}$ nên $\\widehat{IBC} + \\widehat{ICB} = \\dfrac{\\widehat{ABC} + \\widehat{ACB}}{2} = 45^\\circ$.\\\\
Xét $\\Delta IBC$, ta có $\\widehat{BIC} = 180^\\circ - (\\widehat{IBC} + \\widehat{ICB}) = 180^\\circ - 45^\\circ = 135^\\circ$ (không phụ thuộc vào $\\widehat{B}$ và $\\widehat{C}$).\\\\
Với $\\widehat{ACB} = %s^\\circ$, trong $\\Delta EDC$ vuông tại $E$ ta có $\\widehat{EDC} = 90^\\circ - \\widehat{ACB} = 90^\\circ - %s^\\circ = %s^\\circ$.\\\\
Mặt khác, $\\widehat{ABC} = 90^\\circ - %s^\\circ = %s^\\circ \\Rightarrow \\widehat{IBA} = \\dfrac{1}{2}\\widehat{ABC} = %s^\\circ$.\\\\
Vì $AI$ là phân giác góc vuông $\\widehat{BAC}$ nên $\\widehat{IAB} = 45^\\circ$. Góc ngoài $\\widehat{BID}$ tại đỉnh $I$ của $\\Delta AIB$ bằng $\\widehat{IAB} + \\widehat{IBA} = 45^\\circ + %s^\\circ = %s^\\circ$.
\\end{enumEX}'''
        % (str(gamma), str(gamma), str(gB), str(gamma), str(gB), str(gB // 2), str(gB // 2), str(bid))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
