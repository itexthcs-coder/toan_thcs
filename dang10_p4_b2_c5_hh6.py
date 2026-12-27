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

def bt_dang10_p4_b2_c5_hh6(self):
    # Dạng 10: Quy luật tính đối xứng của đa giác đều số cạnh chẵn vs lẻ và bài toán chu vi, đường chéo chính (TikZ)
    k = random.choice([2, 3, 4, 5, 6, 7, 8])
    p = 12 * k
    a_tri = p // 3
    a_sq = p // 4
    a_hex = p // 6
    diag_hex = 2 * a_hex
    diff_val = abs(a_tri - diag_hex)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.75, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\begin{scope}[shift={(-4.8,0)}]\n'
        '\\draw[line width=1pt] (90:1.0)--(210:1.0)--(330:1.0)--cycle;\n'
        '\\fill (0,0) circle (1pt) node[above=1pt] {$O_1$};\n'
        '\\node at (0,-1.45) {Tam giác đều};\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(-1.6,0)}]\n'
        '\\draw[line width=1pt] (-0.85,-0.85) rectangle (0.85,0.85);\n'
        '\\fill (0,0) circle (1pt) node[below] {$O_2$};\n'
        '\\node at (0,-1.45) {Hình vuông};\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(1.6,0)}]\n'
        '\\draw[line width=1pt] (90:1.0)--(162:1.0)--(234:1.0)--(306:1.0)--(18:1.0)--cycle;\n'
        '\\fill (0,0) circle (1pt) node[below] {$O_3$};\n'
        '\\node at (0,-1.45) {Ngũ giác đều};\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(4.8,0)}]\n'
        '\\draw[line width=1pt] (0:1.0)--(60:1.0)--(120:1.0)--(180:1.0)--(240:1.0)--(300:1.0)--cycle;\n'
        '\\fill (0,0) circle (1pt) node[below] {$O_4$};\n'
        '\\node at (0,-1.45) {Lục giác đều};\n'
        '\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Quan sát $4$ hình đều có tâm ở chính giữa là tam giác đều ($3$ cạnh), hình vuông ($4$ cạnh), ngũ giác đều ($5$ cạnh) và lục giác đều ($6$ cạnh) như hình vẽ. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lập bảng cho biết số trục đối xứng và việc có hay không tâm đối xứng của mỗi hình. Từ đó rút ra nhận xét về tâm đối xứng của các đa giác có các cạnh, các góc bằng nhau khi số cạnh là số chẵn và khi số cạnh là số lẻ.\n'
        '\\item Giả sử tam giác đều, hình vuông và lục giác đều nói trên đều có cùng chu vi bằng $%s\\text{ cm}$. Hãy tính độ dài cạnh của mỗi hình đó và tính hiệu giữa độ dài đường chéo chính của lục giác đều (đi qua tâm đối xứng $O_4$) với độ dài cạnh của hình vuông.\n'
        '\\end{enumEX}'
        % (tikz, p)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bảng thống kê tính đối xứng của $4$ hình:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|}\n'
        '\\hline\n'
        '\\textbf{Hình} & \\textbf{Số cạnh} & \\textbf{Số trục đối xứng} & \\textbf{Có tâm đối xứng không?} \\\\\n'
        '\\hline\n'
        'Tam giác đều & $3$ & $3$ & Không \\\\\n'
        '\\hline\n'
        'Hình vuông & $4$ & $4$ & Có ($O_2$) \\\\\n'
        '\\hline\n'
        'Ngũ giác đều & $5$ & $5$ & Không \\\\\n'
        '\\hline\n'
        'Lục giác đều & $6$ & $6$ & Có ($O_4$) \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\textbf{Nhận xét:} Với các hình đa giác có tất cả các cạnh và các góc bằng nhau, nếu số cạnh là \\textbf{số chẵn} ($4, 6, \\dots$) thì mỗi đỉnh đều có một đỉnh đối diện qua tâm nên hình \\textbf{có tâm đối xứng}; nếu số cạnh là \\textbf{số lẻ} ($3, 5, \\dots$) thì khi quay nửa vòng, đỉnh đối diện không trùng vào đỉnh nào nên hình \\textbf{không có tâm đối xứng}.\n'
        '\\item Với chu vi cùng bằng $%s\\text{ cm}$:\\\\\n'
        '- Độ dài cạnh tam giác đều là: $\\dfrac{%s}{3} = %s\\text{ (cm)}$.\\\\\n'
        '- Độ dài cạnh hình vuông là: $\\dfrac{%s}{4} = %s\\text{ (cm)}$.\\\\\n'
        '- Độ dài cạnh lục giác đều là: $\\dfrac{%s}{6} = %s\\text{ (cm)}$.\\\\\n'
        'Độ dài đường chéo chính của lục giác đều đi qua tâm đối xứng $O_4$ bằng hai lần cạnh lục giác đều: $2 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Hiệu giữa độ dài đường chéo chính của lục giác đều ($%s\\text{ cm}$) và cạnh hình vuông ($%s\\text{ cm}$) là: $%s - %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}'
        % (p, p, a_tri, p, a_sq, p, a_hex, a_hex, diag_hex, diag_hex, a_sq, diag_hex, a_sq, diag_hex - a_sq)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
