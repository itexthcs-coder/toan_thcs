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

def bt_dang18_p4_b4_c9_hh7(self):
    k = random.choice([2, 3, 4, 5])
    ab = 15 * k
    bc = 24 * k
    am = 9 * k
    p_half = 27 * k
    S = 108 * k * k
    gm = 3 * k
    im = 4 * k
    ig = k

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (7.2,0);\n'
        '\\coordinate (M) at (3.6,0);\n'
        '\\coordinate (A) at (3.6,2.7);\n'
        '\\coordinate (G) at (3.6,0.9);\n'
        '\\coordinate (I) at (3.6,1.2);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt] (A)--(M);\n'
        '\\draw[line width=1pt, dashed] (B)--(I) (C)--(I);\n'
        '\\draw[line width=0.8pt] (M) rectangle ++(0.22,0.22);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (G) circle (1pt) node[left] {$G$};\n'
        '\\fill (I) circle (1pt) node[right] {$I$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Mặt cắt phần áp mái của một ngôi nhà có dạng $\\Delta ABC$ cân tại $A$ với hai mái kèo $AB = AC = %s\\text{ dm}$, xà ngang $BC = %s\\text{ dm}$ và thanh chống đứng $AM = %s\\text{ dm}$, trong đó $M$ là trung điểm của $BC$ (như hình vẽ). Kỹ sư gắn đèn chùm tại trọng tâm $G$ và đặt cảm biến tại giao điểm $I$ của ba đường phân giác trong $\\Delta ABC$.
%s
\\begin{enumEX}[a)]{1}
\\item Chứng minh thanh chống đứng $AM \\perp BC$ và giải thích vì sao hai điểm $G$ và $I$ cùng nằm trên thanh $AM$.
\\item Tính độ dài $GM$, diện tích mặt cắt $\\Delta ABC$, khoảng cách $IM$ từ cảm biến đến xà ngang $BC$ và khoảng cách $IG$ giữa hai thiết bị.
\\end{enumEX}'''
        % (str(ab), str(bc), str(am), tikz_code)
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Xét $\\Delta ABM$ và $\\Delta ACM$ có: $AB = AC$, $MB = MC$, $AM$ chung, suy ra $\\Delta ABM = \\Delta ACM$ (c.c.c).\\\\
Từ đó $\\widehat{AMB} = \\widehat{AMC} = 90^\\circ$ (nên $AM \\perp BC$) và $\\widehat{BAM} = \\widehat{CAM}$ (nên $AM$ là đường phân giác của $\\widehat{BAC}$).\\\\
Vì $AM$ vừa là đường trung tuyến vừa là đường phân giác xuất phát từ $A$ nên cả trọng tâm $G$ và giao điểm ba đường phân giác $I$ cùng nằm trên thanh $AM$.
\\item Vì $G$ là trọng tâm nên $GM = \\dfrac{1}{3}AM = \\dfrac{%s}{3} = %s\\text{ dm}$.\\\\
Diện tích mặt cắt $\\Delta ABC$ là $S_{\\Delta ABC} = \\dfrac{1}{2}AM \\cdot BC = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ dm}^2$.\\\\
Vì $I$ là giao điểm ba đường phân giác và $IM \\perp BC$ nên $I$ cách đều ba cạnh một khoảng bằng $IM$. Do đó:\\\\
$S_{\\Delta ABC} = \\dfrac{1}{2}IM \\cdot (AB + BC + CA) \\Rightarrow %s = \\dfrac{1}{2}IM \\cdot (%s + %s + %s) = %s \\cdot IM$.\\\\
Suy ra $IM = \\dfrac{%s}{%s} = %s\\text{ dm}$.\\\\
Khoảng cách giữa hai thiết bị là $IG = IM - GM = %s - %s = %s\\text{ dm}$.
\\end{enumEX}'''
        % (str(am), str(gm), str(am), str(bc), str(S), str(S), str(ab), str(bc), str(ab), str(p_half), str(S), str(p_half), str(im), str(im), str(gm), str(ig))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
