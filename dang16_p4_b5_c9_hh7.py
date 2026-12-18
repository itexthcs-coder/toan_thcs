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

def bt_dang16_p4_b5_c9_hh7(self):
    R = random.randint(20, 50)
    bc = random.randint(16, 2 * R - 6)
    tot = 3 * R
    p_obc = 2 * R + bc

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (6,0);\n'
        '\\coordinate (A) at (2.2,4.0);\n'
        '\\coordinate (O) at (3.0,1.52);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt, dashed] (O)--(A) (O)--(B) (O)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Ba khu dân cư đặt tại ba đỉnh của một tam giác nhọn $ABC$. Chính quyền cần chọn vị trí $O$ bên trong tam giác để đặt trạm cấp nước cách đều cả ba khu dân cư và kéo ba đường ống thẳng từ $O$ đến $A, B, C$ (như hình vẽ).
%s
\\begin{enumEX}[a)]{1}
\\item Trình bày cách xác định vị trí điểm $O$ trên bản đồ và giải thích vì sao khoảng cách từ $O$ tới ba khu dân cư bằng nhau ($OA = OB = OC$).
\\item Biết khoảng cách từ trạm $O$ đến khu dân cư $A$ là $%s\\text{ m}$ và khoảng cách giữa hai khu dân cư $B, C$ là $%s\\text{ m}$. Tính tổng chiều dài ba đoạn ống dẫn $OA + OB + OC$ và chu vi khu vực $\\Delta OBC$.
\\end{enumEX}'''
        % (tikz_code, str(R), str(bc))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì điểm cách đều ba đỉnh $A, B, C$ của tam giác chính là giao điểm của ba đường trung trực, nên trên bản đồ ta vẽ đường trung trực của hai cạnh bất kì (ví dụ $AB$ và $AC$); giao điểm của hai đường thẳng này chính là vị trí $O$ cần tìm.\\\\
Do $O$ nằm trên đường trung trực của $AB$ và $AC$ nên $OA = OB$ và $OA = OC$, suy ra $OA = OB = OC$.
\\item Vì $OA = OB = OC = %s\\text{ m}$ nên:\\\\
Tổng chiều dài ba đoạn ống dẫn là $OA + OB + OC = 3 \\cdot %s = %s\\text{ m}$.\\\\
Chu vi khu vực $\\Delta OBC$ là $OB + OC + BC = %s + %s + %s = %s\\text{ m}$.
\\end{enumEX}'''
        % (str(R), str(R), str(tot), str(R), str(R), str(bc), str(p_obc))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
