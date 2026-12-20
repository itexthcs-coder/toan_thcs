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


def bt_dang19_p4_b1_c1_ds6(self):
    p_inner = random.choice(['Thủy tinh', 'Kim tinh', 'Trái Đất', 'Hỏa tinh'])
    p_outer = random.choice(['Mộc tinh', 'Thổ tinh', 'Thiên Vương tinh', 'Hải Vương tinh'])

    noidungcauhoi = (
        """Hệ Mặt Trời gồm có Mặt Trời ở trung tâm và $8$ thiên thể quay quanh Mặt Trời gọi là các hành tinh: Thủy tinh, Kim tinh, Trái Đất, Hỏa tinh, Mộc tinh, Thổ tinh, Thiên Vương tinh và Hải Vương tinh. Gọi $S$ là tập hợp tất cả các hành tinh của Hệ Mặt Trời.
\\begin{enumEX}[a)]{1}
\\item Viết tập hợp $S$ bằng cách liệt kê các phần tử. Trong ba thiên thể là Mặt Trời, %s, %s, thiên thể nào thuộc $S$, thiên thể nào không thuộc $S$? Dùng kí hiệu $\\in, \\notin$ để biểu diễn.
\\item Gọi $T$ là tập hợp $4$ hành tinh gần Mặt Trời nhất (vòng trong) và $G$ là tập hợp $4$ hành tinh còn lại (vòng ngoài). Viết tập hợp $T$, $G$ và cho biết giao hai tập hợp $T \\cap G$ có phần tử nào không?
\\end{enumEX}"""
        % (p_inner, p_outer)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Tập hợp các hành tinh của Hệ Mặt Trời viết theo cách liệt kê là:\\\\
$S = \\{\\text{Thủy tinh}; \\text{Kim tinh}; \\text{Trái Đất}; \\text{Hỏa tinh}; \\text{Mộc tinh}; \\text{Thổ tinh}; \\text{Thiên Vương tinh}; \\text{Hải Vương tinh}\\}$.\\\\
Mặt Trời là ngôi sao ở trung tâm (không phải hành tinh) nên $\\text{Mặt Trời} \\notin S$; còn %s và %s đều là hành tinh nên $\\text{%s} \\in S$ và $\\text{%s} \\in S$.
\\item Hai tập hợp $T$ và $G$ lần lượt là:
\\begin{itemize}
\\item $T = \\{\\text{Thủy tinh}; \\text{Kim tinh}; \\text{Trái Đất}; \\text{Hỏa tinh}\\}$.
\\item $G = \\{\\text{Mộc tinh}; \\text{Thổ tinh}; \\text{Thiên Vương tinh}; \\text{Hải Vương tinh}\\}$.
\\end{itemize}
Vì không có hành tinh nào vừa thuộc nhóm $4$ hành tinh vòng trong vừa thuộc nhóm $4$ hành tinh vòng ngoài nên tập hợp giao $T \\cap G$ không có phần tử nào.
\\end{enumEX}"""
        % (p_inner, p_outer, p_inner, p_outer)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
