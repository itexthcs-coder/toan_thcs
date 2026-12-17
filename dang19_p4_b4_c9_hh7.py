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

def bt_dang19_p4_b4_c9_hh7(self):
    alpha = random.randrange(40, 88, 4)
    beta = random.randint(24, (150 - alpha) // 2)
    gB = 2 * beta
    bic = 90 + alpha // 2
    adb = 180 - gB - alpha // 2
    adc = gB + alpha // 2

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (6,0);\n'
        '\\coordinate (A) at (2.2,3.8);\n'
        '\\coordinate (D) at (2.5,0);\n'
        '\\coordinate (I) at (2.37,1.42);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt] (A)--(D);\n'
        '\\draw[line width=1pt, dashed] (B)--(I)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (I) circle (1pt) node[above right] {$I$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Ba thôn $A, B, C$ nằm tại ba đỉnh của một tam giác. Người ta đặt một trạm phát sóng tại vị trí $I$ là giao điểm hai đường phân giác của $\\widehat{ABC}$ và $\\widehat{ACB}$. Đường thẳng $AI$ cắt tuyến đường $BC$ tại trạm biến áp $D$ (như hình vẽ).
%s
\\begin{enumEX}[a)]{1}
\\item Chứng minh $AI$ là tia phân giác của góc $\\widehat{BAC}$ và giải thích vì sao góc phủ sóng $\\widehat{BIC}$ luôn lớn hơn $90^\\circ$.
\\item Biết $\\widehat{BAC} = %s^\\circ$ và $\\widehat{ABC} = %s^\\circ$. Hãy tính số đo góc $\\widehat{BIC}$ và hai góc $\\widehat{ADB}, \\widehat{ADC}$ hợp bởi tuyến đường $AD$ với tuyến đường $BC$.
\\end{enumEX}'''
        % (tikz_code, str(alpha), str(gB))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì ba đường phân giác của $\\Delta ABC$ cùng đi qua một điểm nên giao điểm $I$ của hai đường phân giác xuất phát từ $B$ và $C$ cũng nằm trên đường phân giác của $\\widehat{BAC}$. Vậy $AI$ là tia phân giác của $\\widehat{BAC}$.\\\\
Trong $\\Delta IBC$, ta có $\\widehat{IBC} + \\widehat{ICB} = \\dfrac{\\widehat{ABC} + \\widehat{ACB}}{2} = \\dfrac{180^\\circ - \\widehat{BAC}}{2} = 90^\\circ - \\dfrac{\\widehat{BAC}}{2}$.\\\\
Do đó $\\widehat{BIC} = 180^\\circ - \\left(90^\\circ - \\dfrac{\\widehat{BAC}}{2}\\right) = 90^\\circ + \\dfrac{\\widehat{BAC}}{2} > 90^\\circ$.
\\item Thay $\\widehat{BAC} = %s^\\circ$, ta có $\\widehat{BIC} = 90^\\circ + \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\\\
Vì $AD$ là phân giác của $\\widehat{BAC}$ nên $\\widehat{BAD} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\\\
Xét $\\Delta ABD$, góc ngoài $\\widehat{ADC} = \\widehat{ABD} + \\widehat{BAD} = %s^\\circ + %s^\\circ = %s^\\circ$.\\\\
Do $\\widehat{ADB}$ và $\\widehat{ADC}$ là hai góc kề bù nên $\\widehat{ADB} = 180^\\circ - %s^\\circ = %s^\\circ$.
\\end{enumEX}'''
        % (str(alpha), str(alpha), str(bic), str(alpha), str(alpha // 2), str(gB), str(alpha // 2), str(adc), str(adc), str(adb))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
