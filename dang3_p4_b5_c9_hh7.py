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

def bt_dang3_p4_b5_c9_hh7(self):
    alpha = random.randint(22, 38)
    gA = 2 * alpha
    gB = 90 - alpha
    obc = 90 - 2 * alpha
    boc = 4 * alpha

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ nhọn, cân tại $A$, vẽ đường trung tuyến $AI$ ($I \\in BC$). Gọi $O$ là giao điểm ba đường trung trực của $\\Delta ABC$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $AI$ là đường trung trực của cạnh $BC$, từ đó suy ra điểm $O$ nằm trên đoạn thẳng $AI$.
\\item Biết $\\widehat{BAC} = %s^\\circ$, hãy tính số đo các góc $\\widehat{OBA}, \\widehat{OBC}$ và $\\widehat{BOC}$.
\\end{enumEX}'''
        % str(gA)
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Xét $\\Delta ABI$ và $\\Delta ACI$ có $AB = AC$, $IB = IC$, $AI$ chung nên $\\Delta ABI = \\Delta ACI$ (c.c.c).\\\\
Suy ra $\\widehat{AIB} = \\widehat{AIC}$. Mà hai góc này kề bù nên $\\widehat{AIB} = \\widehat{AIC} = 90^\\circ$, tức $AI \\perp BC$ tại trung điểm $I$ của $BC$.\\\\
Vậy $AI$ là đường trung trực của cạnh $BC$, nên giao điểm $O$ của ba đường trung trực thuộc đường thẳng $AI$ (vì $\\Delta ABC$ nhọn nên $O$ nằm bên trong tam giác, tức trên đoạn thẳng $AI$).
\\item Từ $\\Delta ABI = \\Delta ACI$ suy ra $AI$ là phân giác của $\\widehat{BAC}$, nên $\\widehat{OAB} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\\\
Vì $OA = OB$ nên $\\Delta OAB$ cân tại $O$, do đó $\\widehat{OBA} = \\widehat{OAB} = %s^\\circ$.\\\\
Trong $\\Delta ABC$ cân tại $A$, ta có $\\widehat{ABC} = \\dfrac{180^\\circ - %s^\\circ}{2} = %s^\\circ$, suy ra $\\widehat{OBC} = \\widehat{ABC} - \\widehat{OBA} = %s^\\circ - %s^\\circ = %s^\\circ$.\\\\
Tương tự $\\widehat{OCB} = %s^\\circ$, nên trong $\\Delta OBC$ ta có $\\widehat{BOC} = 180^\\circ - 2 \\cdot %s^\\circ = %s^\\circ$.
\\end{enumEX}'''
        % (str(gA), str(alpha), str(alpha), str(gA), str(gB), str(gB), str(alpha), str(obc), str(obc), str(obc), str(boc))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
