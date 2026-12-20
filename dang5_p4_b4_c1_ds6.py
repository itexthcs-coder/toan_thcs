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

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

def bt_dang5_p4_b4_c1_ds6(self):
    step = random.choice([2, 3, 5, 10])
    # Fixed ticks 0..9: arrow 0->8, back 8->3 (length 5) -> 8*step - 5*step = 3*step
    total = 8 * step
    sub_v = 5 * step
    res_v = 3 * step
    extra = total + step
    labels_tikz = " ".join(["\\draw[line width=1pt] (%d,-0.12)--(%d,0.12) node[below=4pt] {$%d$};" % (i, i, i * step) for i in range(10)])

    tikz = """\\begin{center}
\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[->, line width=1pt] (0,0)--(9.6,0);
%s
\\node[above=2pt] at (0,0.05) {$O$};
\\draw[->, line width=1pt] (0,0.95)--(8,0.95);
\\node[above] at (4,0.95) {$%s$};
\\draw[->, dashed, line width=1pt] (8,0.45)--(3,0.45);
\\node[above] at (5.5,0.45) {$%s$};
\\draw[->, dashed, line width=1pt] (0,-0.85)--(3,-0.85);
\\node[below] at (1.5,-0.85) {$%s$};
\\draw[dotted, line width=0.8pt] (8,0)--(8,0.95) (3,-0.85)--(3,0.45);
\\end{tikzpicture}
\\end{center}""" % (labels_tikz, str(total), str(sub_v), str(res_v))

    noidungcauhoi = (
        """Quan sát tia số gốc $O$ được minh họa như hình vẽ sau: %s
\\begin{enumEX}[a)]{1}
\\item Hình vẽ trên minh họa cho phép tính trừ nào? Viết đẳng thức tương ứng và chỉ rõ số bị trừ, số trừ, hiệu.
\\item Trên tia số đó, phép trừ $%s - %s$ có thực hiện được trong tập hợp $\\mathbb{N}$ không? Giải thích.
\\end{enumEX}"""
        % (tikz, str(total), str(extra))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Từ điểm $0$ tiến sang phải đến điểm $%s$, rồi lùi sang trái $%s$ đơn vị về điểm $%s$. Hình vẽ minh họa cho phép trừ $%s - %s = %s$.\\\\
Trong đó: số bị trừ là $%s$, số trừ là $%s$ và hiệu là $%s$.
\\item Trong tập hợp $\\mathbb{N}$, phép trừ $a - b$ chỉ thực hiện được nếu $a \\ge b$.\\\\
Vì $%s < %s$ (nếu từ điểm $%s$ lùi sang trái $%s$ đơn vị trên tia số thì sẽ vượt quá gốc $O$ sang bên trái) nên phép trừ $%s - %s$ không thực hiện được trong $\\mathbb{N}$.
\\end{enumEX}"""
        % (total, sub_v, res_v, total, sub_v, res_v, total, sub_v, res_v, total, extra, total, extra, total, extra)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
