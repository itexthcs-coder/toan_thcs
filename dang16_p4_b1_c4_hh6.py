# -*- coding: utf-8 -*-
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
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang16_p4_b1_c4_hh6(self):
    a = random.randint(2, 8)
    dt_6hv = 6 * a * a
    cv_ngoai = 12 * a
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0:1.2)--(60:1.2)--(120:1.2)--(180:1.2)--(240:1.2)--(300:1.2)--cycle;\n'
        '\\draw[line width=1pt] (0:1.2)--(2.239,0.6)--(1.639,1.639)--(60:1.2);\n'
        '\\draw[line width=1pt] (60:1.2)--(0.6,2.239)--(-0.6,2.239)--(120:1.2);\n'
        '\\draw[line width=1pt] (120:1.2)--(-1.639,1.639)--(-2.239,0.6)--(180:1.2);\n'
        '\\draw[line width=1pt] (180:1.2)--(-2.239,-0.6)--(-1.639,-1.639)--(240:1.2);\n'
        '\\draw[line width=1pt] (240:1.2)--(-0.6,-2.239)--(0.6,-2.239)--(300:1.2);\n'
        '\\draw[line width=1pt] (300:1.2)--(1.639,-1.639)--(2.239,-0.6)--(0:1.2);\n'
        '\\draw[line width=1pt, dashed] (1.639,1.639)--(0.6,2.239) (-0.6,2.239)--(-1.639,1.639) (-2.239,0.6)--(-2.239,-0.6) (-1.639,-1.639)--(-0.6,-2.239) (0.6,-2.239)--(1.639,-1.639) (2.239,-0.6)--(2.239,0.6);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Trong một công viên, người ta thiết kế một hồ nước ở chính giữa dạng hình lục giác đều cạnh bằng $%s\\text{ m}$. Dọc theo $6$ cạnh của hồ nước, người ta xây dựng $6$ bồn hoa hình vuông cạnh $%s\\text{ m}$ áp sát vào mỗi cạnh hồ; phần khoảng trống giữa hai bồn hoa liền kề được trồng cỏ (phần viền nét đứt tạo thành $6$ tam giác ở xung quanh như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính tổng diện tích của cả $6$ bồn hoa hình vuông.\n'
        '\\item Tính số đo góc tại mỗi đỉnh hồ của một khoảng trống trồng cỏ, từ đó chứng tỏ mỗi khoảng trống trồng cỏ đó là một hình tam giác đều cạnh $%s\\text{ m}$.\n'
        '\\item Người ta lắp hàng rào bảo vệ dọc theo đường viền ngoài cùng (bao gồm cạnh ngoài của $6$ bồn hoa và $6$ cạnh nét đứt của $6$ bãi cỏ tam giác đều). Tính tổng chiều dài hàng rào cần lắp.\n'
        '\\end{enumEX}' % (a, a, tikz, a)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Diện tích của một bồn hoa hình vuông cạnh $%s\\text{ m}$ là: $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        'Tổng diện tích của cả $6$ bồn hoa là: $6 \\cdot %s = %s\\text{ (m}^2\\text{)}$.\n'
        '\\item Tại mỗi đỉnh của hồ nước hình lục giác đều: góc của hồ bằng $120^\\circ$, góc của hai bồn hoa hình vuông hai bên đều bằng $90^\\circ$.\\\\\n'
        'Do đó góc của khoảng trống trồng cỏ tại đỉnh hồ là: $360^\\circ - 120^\\circ - 90^\\circ - 90^\\circ = 60^\\circ$.\\\\\n'
        'Khoảng trống đó có hai cạnh xuất phát từ đỉnh hồ đều bằng $%s\\text{ m}$ và góc xen giữa bằng $60^\\circ$ nên nó chính là một tam giác đều cạnh $%s\\text{ m}$ (nhờ đó các góc còn lại cũng bằng $60^\\circ$ và cạnh ngoài nét đứt bằng $%s\\text{ m}$).\n'
        '\\item Đường viền ngoài cùng của toàn bộ khu vực gồm $6$ cạnh ngoài của $6$ bồn hoa hình vuông và $6$ cạnh ngoài của $6$ bãi cỏ tam giác đều, tất cả đều có độ dài bằng $%s\\text{ m}$.\\\\\n'
        'Vậy tổng chiều dài hàng rào là: $(6 + 6) \\cdot %s = 12 \\cdot %s = %s\\text{ (m)}$.\n'
        '\\end{enumEX}' % (a, a, a, a * a, a * a, dt_6hv, a, a, a, a, a, a, cv_ngoai)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
