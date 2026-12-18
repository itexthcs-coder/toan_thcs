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

def bt_dang10_p4_b5_c9_hh7(self):
    alpha = random.randint(25, 48)
    beta = random.randint(alpha + 14, 76)
    bnc = alpha
    anb = beta - alpha

    noidungcauhoi = (
        '''Cho ba điểm phân biệt $A, B, C$ thẳng hàng theo thứ tự đó. Gọi $d$ là đường thẳng vuông góc với đường thẳng $AB$ tại $A$. Lấy điểm $M$ thuộc $d$ ($M \\neq A$), vẽ đường thẳng $CM$. Qua $B$ kẻ đường thẳng vuông góc với $CM$, cắt $d$ tại $N$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $N$ là trực tâm của $\\Delta MBC$, từ đó chứng minh đường thẳng $BM$ vuông góc với đường thẳng $CN$.
\\item Biết $\\widehat{BMC} = %s^\\circ$ và $\\widehat{ABM} = %s^\\circ$. Hãy tính số đo các góc $\\widehat{BNC}$ và $\\widehat{ANB}$.
\\end{enumEX}'''
        % (str(alpha), str(beta))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $A, B, C$ thẳng hàng nên $BC$ trùng với đường thẳng $AB$, mà $d \\perp AB$ tại $A$ nên đường thẳng $MA \\perp BC$ tại $A$, tức $MA$ là một đường cao của $\\Delta MBC$.\\\\
Lại có đường thẳng $BN \\perp MC$ (giả thiết) nên $BN$ là đường cao thứ hai của $\\Delta MBC$.\\\\
Hai đường cao $MA$ và $BN$ cắt nhau tại $N$ nên $N$ là trực tâm của $\\Delta MBC$.\\\\
Vì vậy đường cao thứ ba kẻ từ $C$ đi qua $N$ phải vuông góc với $BM$, tức là $BM \\perp CN$.
\\item Gọi $F$ là giao điểm của $BN$ với $MC$ ($BF \\perp MC$) và $E$ là giao điểm của $CN$ với $BM$ ($CE \\perp BM$).\\\\
Trong $\\Delta BMF$ vuông tại $F$, ta có $\\widehat{MBF} = 90^\\circ - \\widehat{BMC} = 90^\\circ - %s^\\circ = %s^\\circ$.\\\\
Vì $\\widehat{EBN}$ và $\\widehat{MBF}$ là hai góc đối đỉnh nên $\\widehat{EBN} = %s^\\circ$. Trong $\\Delta EBN$ vuông tại $E$, ta có $\\widehat{BNC} = \\widehat{BNE} = 90^\\circ - %s^\\circ = %s^\\circ$.\\\\
Mặt khác $\\widehat{ABE} = 180^\\circ - \\widehat{ABM} = 180^\\circ - %s^\\circ = %s^\\circ$. Vì tia $BN$ nằm giữa hai tia $BA$ và $BE$ nên $\\widehat{ABN} = \\widehat{ABE} - \\widehat{EBN} = %s^\\circ - %s^\\circ = %s^\\circ$.\\\\
Xét $\\Delta ABN$ vuông tại $A$, ta có $\\widehat{ANB} = 90^\\circ - \\widehat{ABN} = 90^\\circ - %s^\\circ = %s^\\circ$.
\\end{enumEX}'''
        % (str(alpha), str(90 - alpha), str(90 - alpha), str(90 - alpha), str(bnc), str(beta), str(180 - beta), str(180 - beta), str(90 - alpha), str(90 - anb), str(90 - anb), str(anb))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
