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

def bt_dang18_p4_b5_c9_hh7(self):
    while True:
        alpha = random.randint(48, 76)
        gB = random.randint(46, 78)
        gC = 180 - alpha - gB
        if 34 <= gC <= 82:
            break
    bhc = 180 - alpha
    hac = 90 - gC

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,1.6);\n'
        '\\coordinate (B) at (4.4,3.2);\n'
        '\\coordinate (C) at (4.8,0.0);\n'
        '\\coordinate (H) at (3.2,1.6);\n'
        '\\coordinate (I) at (4.61,1.52);\n'
        '\\draw[line width=1pt] (A)--(5.5,3.6) node[above] {$b$};\n'
        '\\draw[line width=1pt] (A)--(5.8,-0.33) node[below] {$c$};\n'
        '\\draw[line width=1pt] (B)--(C);\n'
        '\\draw[line width=1pt, dashed] (A)--(I) (B)--(H) (C)--(H);\n'
        '\\fill (A) circle (1pt) node[left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\fill (H) circle (1pt) node[above left] {$H$};\n'
        '\\fill (I) circle (1pt) node[right] {$I$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Hai con đường thẳng $b$ và $c$ cắt nhau tại ngã ba $A$ tạo thành góc nhọn. Kỹ sư muốn xác định hai vị trí đặt trạm dừng $B \\in b$ và $C \\in c$ sao cho cột mốc $H$ nằm bên trong góc $\\widehat{bAc}$ chính là trực tâm của $\\Delta ABC$, tia $AH$ cắt đoạn $BC$ tại $I$ (như hình vẽ).
%s
\\begin{enumEX}[a)]{1}
\\item Hãy trình bày cách dựng hai điểm $B$ trên $b$ và $C$ trên $c$, rồi chứng minh $AI \\perp BC$.
\\item Biết $\\widehat{bAc} = %s^\\circ$ và góc $\\widehat{ABC} = %s^\\circ$. Hãy tính số đo góc $\\widehat{BHC}$ và góc $\\widehat{HAC}$ tạo bởi hướng $AH$ với con đường $c$.
\\end{enumEX}'''
        % (tikz_code, str(alpha), str(gB))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Để $H$ là trực tâm của $\\Delta ABC$, các đường thẳng $BH$ phải vuông góc với $c$ (tức $AC$) và $CH$ phải vuông góc với $b$ (tức $AB$).\\\\
Cách dựng: Qua $H$ kẻ đường thẳng vuông góc với đường thẳng $c$, cắt đường thẳng $b$ tại $B$; qua $H$ kẻ đường thẳng vuông góc với đường thẳng $b$, cắt đường thẳng $c$ tại $C$.\\\\
Khi đó trong $\\Delta ABC$, hai đường cao từ $B$ và $C$ cắt nhau tại $H$ nên $H$ là trực tâm $\\Delta ABC$, do đó $AH$ là đường cao thứ ba, tức là $AI \\perp BC$.
\\item Vì $\\widehat{BAC} = %s^\\circ$ và $H$ là trực tâm của $\\Delta ABC$ nhọn nên $\\widehat{BHC} = 180^\\circ - \\widehat{BAC} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
Trong $\\Delta ABC$, ta có $\\widehat{ACB} = 180^\\circ - (%s^\\circ + %s^\\circ) = %s^\\circ$.\\\\
Vì $\\Delta AIC$ vuông tại $I$ nên $\\widehat{HAC} = \\widehat{IAC} = 90^\\circ - \\widehat{ACB} = 90^\\circ - %s^\\circ = %s^\\circ$.
\\end{enumEX}'''
        % (str(alpha), str(alpha), str(bhc), str(alpha), str(gB), str(gC), str(gC), str(hac))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
