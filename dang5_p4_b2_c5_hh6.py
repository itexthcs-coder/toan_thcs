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

def bt_dang5_p4_b2_c5_hh6(self):
    # Dạng 5: Hoàn thiện hình chữ Z trên lưới ô vuông để nhận tâm O làm tâm đối xứng (TikZ)
    k = random.choice([2, 3, 4, 5, 6])
    area_init = 5 * k * k
    area_add = 2 * k * k
    area_tot = 7 * k * k

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.62, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\foreach \\x/\\y in {0/0, -1/0, 1/0, -1/1, -2/1}{\n'
        '  \\fill[black!30] (\\x,\\y) rectangle (\\x+1,\\y+1);\n'
        '}\n'
        '\\draw[step=1cm, black!60, thin] (-3,-2) grid (3,2);\n'
        '\\fill (0.5,0.5) circle (2.2pt) node[below=2pt] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Trên lưới ô vuông có mỗi ô vuông nhỏ cạnh bằng $%s\\text{ cm}$, cho hình tô xám gồm $5$ ô vuông nhỏ và tâm $O$ nằm chính giữa một ô vuông ở hàng giữa (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xác định số ô vuông nhỏ ít nhất cần tô thêm và mô tả vị trí từng ô cần tô thêm so với ô chứa tâm $O$ để thu được hình hoàn chỉnh nhận $O$ làm tâm đối xứng.\n'
        '\\item Tính diện tích của phần tô thêm và diện tích của cả hình hoàn chỉnh. Cho biết hình hoàn chỉnh thu được có trục đối xứng nào không? Vì sao?\n'
        '\\end{enumEX}'
        % (k, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Quan sát $5$ ô vuông tô xám ban đầu quanh ô chứa tâm $O$:\\\\\n'
        '- Ô chứa tâm $O$ tự đối xứng với chính nó qua $O$.\\\\\n'
        '- Hai ô nằm ngay bên trái và ngay bên phải ô chứa $O$ đã đối xứng nhau qua $O$.\\\\\n'
        '- Hai ô ở hàng phía trên (gồm ô ở trên $1$ hàng và lệch sang trái $1$ cột, và ô ở trên $1$ hàng và lệch sang trái $2$ cột so với $O$) chưa có ô đối xứng tương ứng.\\\\\n'
        'Vì vậy cần tô thêm ít nhất $2$ ô vuông nhỏ ở hàng phía dưới của $O$: một ô lệch sang phải $1$ cột, xuống dưới $1$ hàng và một ô lệch sang phải $2$ cột, xuống dưới $1$ hàng so với ô chứa tâm $O$.\n'
        '\\item Diện tích mỗi ô vuông nhỏ là: $%s^2 = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích phần cần tô thêm là: $2 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Hình hoàn chỉnh gồm $5 + 2 = 7$ ô vuông nên diện tích bằng: $7 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Hình hoàn chỉnh tạo thành dáng chữ Z lệch, không có trục đối xứng nào vì nếu gấp theo đường thẳng ngang, thẳng đứng hay đường chéo qua $O$ thì hai nhánh trên-trái và dưới-phải đều không chồng khít lên nhau.\n'
        '\\end{enumEX}'
        % (k, k * k, k * k, area_add, k * k, area_tot)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
