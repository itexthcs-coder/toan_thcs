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

def bt_dang17_p4_b5_c9_hh7(self):
    R = random.randint(10, 30)
    ab = random.randint(6, 2 * R - 4)
    p_oab = 2 * R + ab
    ac = 2 * R

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (3,0.4);\n'
        '\\coordinate (A) at (0.3,0.4);\n'
        '\\coordinate (C) at (5.7,0.4);\n'
        '\\coordinate (B) at (2.1,2.94);\n'
        '\\draw[line width=1pt] (5.7,0.4) arc (0:180:2.7);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt, dashed] (O)--(B);\n'
        '\\fill (A) circle (1pt) node[left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Một mảnh tôn hình tròn bị cắt mất một phần, chỉ còn lại một cung tròn trên viền ngoài. Bác thợ chọn ba điểm phân biệt $A, B, C$ trên đường viền cung tròn để phục dựng lại tâm $O$ của mảnh tôn ban đầu (như hình vẽ).
%s
\\begin{enumEX}[a)]{1}
\\item Hãy trình bày cách xác định tâm $O$ dựa trên ba điểm $A, B, C$ và giải thích cơ sở toán học.
\\item Khi dựng xong, bác thợ nhận thấy tâm $O$ nằm đúng trên đoạn thẳng $AC$, đồng thời đo được chu vi $\\Delta OAB$ bằng $%s\\text{ cm}$ và dây cung $AB = %s\\text{ cm}$. Hãy giải thích vì sao $\\Delta ABC$ vuông tại $B$, rồi tính bán kính $R$ và đường kính $AC$ của mảnh tôn ban đầu.
\\end{enumEX}'''
        % (tikz_code, str(p_oab), str(ab))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $A, B, C$ nằm trên đường viền tròn tâm $O$ nên $OA = OB = OC$, tức là $O$ cách đều ba đỉnh của $\\Delta ABC$.\\\\
Do đó bác thợ chỉ cần vẽ đường trung trực của hai đoạn thẳng $AB$ và $BC$; giao điểm của hai đường trung trực này chính là tâm $O$ của mảnh tôn ban đầu.
\\item Vì $O$ nằm trên đoạn $AC$ và $OA = OB = OC$ nên $\\Delta OAB, \\Delta OBC$ cân tại $O$, suy ra $\\widehat{OBA} = \\widehat{A}$ và $\\widehat{OBC} = \\widehat{C}$.\\\\
Do tia $BO$ nằm giữa $BA, BC$ nên $\\widehat{ABC} = \\widehat{OBA} + \\widehat{OBC} = \\widehat{A} + \\widehat{C}$.\\\\
Từ $\\widehat{A} + \\widehat{C} + \\widehat{ABC} = 180^\\circ$ suy ra $2\\widehat{ABC} = 180^\\circ \\Rightarrow \\widehat{ABC} = 90^\\circ$, vậy $\\Delta ABC$ vuông tại $B$.\\\\
Chu vi $\\Delta OAB$ là $OA + OB + AB = 2R + %s = %s\\text{ cm}$, suy ra đường kính $AC = 2R = %s - %s = %s\\text{ cm}$.\\\\
Vậy bán kính mảnh tôn ban đầu là $R = \\dfrac{%s}{2} = %s\\text{ cm}$.
\\end{enumEX}'''
        % (str(ab), str(p_oab), str(p_oab), str(ab), str(ac), str(ac), str(R))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
