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

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def bt_dang16_p4_b3_c3_ds6(self):
    t = random.choice([2, 3, 4])
    k = random.choice([4, 5, 6, 7])
    a1 = -random.choice([1, 2, 3])
    b1_cards = [k, a1, t - a1]
    a2 = random.choice([3, 4, 5])
    b2 = -random.choice([2, 3])
    b2_cards = [a2, b2, t - a2 - b2]
    c3_1 = -random.choice([4, 5, 6])
    c3_2 = random.choice([7, 8, 9])
    c3_3 = (t - k) - (c3_1 + c3_2)
    b3_cards = [c3_1, c3_2, c3_3]

    s1, s2, s3 = sum(b1_cards), sum(b2_cards), sum(b3_cards)
    total_all = s1 + s2 + s3

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt] (0,0) rectangle (2.6,1.2);\n"
        "\\node at (1.3,0.6) {$%s;\\, %s;\\, %s$};\n"
        "\\node[below] at (1.3,-0.1) {Hộp $1$};\n"
        "\\draw[line width=1pt] (3.4,0) rectangle (6.0,1.2);\n"
        "\\node at (4.7,0.6) {$%s;\\, %s;\\, %s$};\n"
        "\\node[below] at (4.7,-0.1) {Hộp $2$};\n"
        "\\draw[line width=1pt] (6.8,0) rectangle (9.4,1.2);\n"
        "\\node at (8.1,0.6) {$%s;\\, %s;\\, %s$};\n"
        "\\node[below] at (8.1,-0.1) {Hộp $3$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
        % (b1_cards[0], b1_cards[1], b1_cards[2],
           b2_cards[0], b2_cards[1], b2_cards[2],
           b3_cards[0], b3_cards[1], b3_cards[2])
    )

    noidungcauhoi = (
        "Có ba chiếc hộp đựng các tấm bìa ghi số nguyên như hình vẽ dưới đây:\n"
        + tikz +
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính tổng các số ghi trên các tấm bìa trong từng hộp và cho biết khi tổng ba hộp bằng nhau thì mỗi hộp phải có tổng bằng bao nhiêu.\n"
        "\\item Hãy chỉ ra cách chuyển một tấm bìa từ hộp này sang hộp khác để tổng các số trên các tấm bìa trong mỗi hộp đều bằng nhau và kiểm tra lại bằng phép tính.\n"
        "\\end{enumEX}"
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tổng các số ở từng hộp ban đầu là:\\\\"
        "- Hộp $1$: $%s + %s + %s = %s$;\\\\"
        "- Hộp $2$: $%s + %s + %s = %s$;\\\\"
        "- Hộp $3$: $%s + %s + %s = %s$.\\\\"
        "Tổng tất cả $9$ tấm bìa ở cả $3$ hộp là: $%s + %s + (%s) = %s$.\\\\"
        "Khi ba hộp có tổng bằng nhau thì tổng của mỗi hộp phải bằng: $%s : 3 = %s$.\n"
        "\\item So sánh với tổng chung $%s$, Hộp $1$ thừa $%s - %s = %s$, Hộp $2$ vừa đủ $%s$, Hộp $3$ thiếu $%s - (%s) = %s$.\\\\"
        "Vậy ta chuyển tấm bìa ghi số $%s$ từ Hộp $1$ sang Hộp $3$.\\\\"
        "Kiểm tra lại sau khi chuyển: Hộp $1$ còn $(%s) + %s = %s$; Hộp $3$ có $(%s) + %s = %s$ (ba hộp đều bằng $%s$)."
        "\n\\end{enumEX}"
        % (b1_cards[0], fmt_p(b1_cards[1]), fmt_p(b1_cards[2]), s1,
           b2_cards[0], fmt_p(b2_cards[1]), fmt_p(b2_cards[2]), s2,
           fmt_p(c3_1), c3_2, fmt_p(c3_3), s3,
           s1, s2, s3, total_all, total_all, t,
           t, s1, t, k, t, t, s3, k,
           k,
           b1_cards[1], fmt_p(b1_cards[2]), t,
           s3, k, t, t)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
