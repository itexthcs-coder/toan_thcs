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

def bt_dang16_p4_b4_c3_ds6(self):
    scores = [10, 7, 3, -1, -3]
    n_darts = random.choice([5, 6])

    def rand_counts(total):
        c = [0, 0, 0, 0, 0]
        for _ in range(total):
            c[random.randint(0, 4)] += 1
        return c

    while True:
        an = rand_counts(n_darts)
        binh = rand_counts(n_darts)
        cuong = rand_counts(n_darts)
        s_an = sum(c * s for c, s in zip(an, scores))
        s_binh = sum(c * s for c, s in zip(binh, scores))
        s_cuong = sum(c * s for c, s in zip(cuong, scores))
        if len({s_an, s_binh, s_cuong}) == 3:
            break

    hi = max(s_an, s_binh, s_cuong)
    lo = min(s_an, s_binh, s_cuong)
    hi_name = "An" if s_an == hi else ("Bình" if s_binh == hi else "Cường")
    lo_name = "Cường" if s_cuong == lo else ("Bình" if s_binh == lo else "An")

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.6, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt] (0,0) circle (2.5);\n"
        "\\draw[line width=1pt] (0,0) circle (2.0);\n"
        "\\draw[line width=1pt] (0,0) circle (1.5);\n"
        "\\draw[line width=1pt] (0,0) circle (1.0);\n"
        "\\draw[line width=1pt] (0,0) circle (0.5);\n"
        "\\node at (0,0) {$10$};\n"
        "\\node at (0,-0.75) {$7$};\n"
        "\\node at (0,-1.25) {$3$};\n"
        "\\node at (0,-1.75) {$-1$};\n"
        "\\node at (0,-2.25) {$-3$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )
    tbl = (
        "\\begin{center}\n"
        "\\begin{tabular}{|l|c|c|c|c|c|}\n"
        "\\hline\n"
        "\\textbf{Vòng} & $10$ điểm & $7$ điểm & $3$ điểm & $-1$ điểm & $-3$ điểm \\\\\n"
        "\\hline\n"
        "An & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "Bình & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "Cường & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}"
        % tuple(an + binh + cuong)
    )

    noidungcauhoi = (
        "Ba bạn An, Bình, Cường chơi ném tiêu với bia gồm năm vòng $10; 7; 3; -1; -3$ điểm như hình vẽ:\n"
        + tikz +
        "Kết quả số lần trúng mỗi vòng của ba bạn được ghi lại trong bảng sau:\n"
        + tbl + "\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính tổng số điểm mà mỗi bạn An, Bình, Cường đạt được.\n"
        "\\item Xác định bạn đạt điểm cao nhất, bạn đạt điểm thấp nhất và tính hiệu số điểm giữa hai bạn đó.\n"
        "\\end{enumEX}"
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Điểm của từng bạn là:\\\\"
        "- Bạn An: $%s \\cdot 10 + %s \\cdot 7 + %s \\cdot 3 + %s \\cdot (-1) + %s \\cdot (-3) = %s$ (điểm).\\\\"
        "- Bạn Bình: $%s \\cdot 10 + %s \\cdot 7 + %s \\cdot 3 + %s \\cdot (-1) + %s \\cdot (-3) = %s$ (điểm).\\\\"
        "- Bạn Cường: $%s \\cdot 10 + %s \\cdot 7 + %s \\cdot 3 + %s \\cdot (-1) + %s \\cdot (-3) = %s$ (điểm).\n"
        "\\item Bạn %s đạt điểm cao nhất ($%s$ điểm), bạn %s đạt điểm thấp nhất ($%s$ điểm).\\\\"
        "Hiệu số điểm giữa hai bạn đó là: $%s - %s = %s$ (điểm)."
        "\n\\end{enumEX}"
        % (an[0], an[1], an[2], an[3], an[4], s_an,
           binh[0], binh[1], binh[2], binh[3], binh[4], s_binh,
           cuong[0], cuong[1], cuong[2], cuong[3], cuong[4], s_cuong,
           hi_name, hi, lo_name, lo, hi, fmt_p(lo), hi - lo)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
