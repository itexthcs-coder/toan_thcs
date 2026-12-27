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

def bt_dang2_p4_b2_c5_hh6(self):
    # Dạng 2: So sánh tính đối xứng của đường tròn chứa lục giác đều và chứa tam giác đều (TikZ)
    a = random.choice([4, 5, 6, 7, 8])
    b = random.choice([5, 6, 7, 9, 10])
    while b == a:
        b = 9
    cv_hex = 6 * a
    cv_hbh = 4 * a
    sum_3diag = 6 * a
    cv_tri = 3 * b

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\begin{scope}[shift={(-2.8,0)}]\n'
        '\\draw[line width=0.9pt] (0,0) circle (1.6cm);\n'
        '\\foreach \\i/\\lbl in {1/B, 2/A, 3/F, 4/E, 5/D, 6/C}{\n'
        '  \\coordinate (\\lbl) at (\\i*60:1.6);\n'
        '}\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (A)--(D) (B)--(E) (C)--(F);\n'
        '\\fill (0,0) circle (1pt) node[below=2pt] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below right] {$D$};\n'
        '\\fill (E) circle (1pt) node[below left] {$E$};\n'
        '\\fill (F) circle (1pt) node[left] {$F$};\n'
        '\\node at (0,-2.25) {Hình $(H_1)$};\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(2.8,0)}]\n'
        '\\draw[line width=0.9pt] (0,0) circle (1.6cm);\n'
        '\\coordinate (M) at (90:1.6);\n'
        '\\coordinate (N) at (210:1.6);\n'
        '\\coordinate (P) at (330:1.6);\n'
        '\\draw[line width=1pt] (M)--(N)--(P)--cycle;\n'
        '\\fill (0,0) circle (1pt) node[below] {$I$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$};\n'
        '\\fill (N) circle (1pt) node[below left] {$N$};\n'
        '\\fill (P) circle (1pt) node[below right] {$P$};\n'
        '\\node at (0,-2.25) {Hình $(H_2)$};\n'
        '\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình $(H_1)$ gồm đường tròn tâm $O$ đi qua $6$ đỉnh của lục giác đều $ABCDEF$ cạnh $%s\\text{ cm}$ và hình $(H_2)$ gồm đường tròn tâm $I$ đi qua $3$ đỉnh của tam giác đều $MNP$ cạnh $%s\\text{ cm}$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong hai hình $(H_1)$ và $(H_2)$, hình nào có tâm đối xứng? Hình nào không có tâm đối xứng nhưng có trục đối xứng? Hãy giải thích rõ và nêu số trục đối xứng của mỗi hình.\n'
        '\\item Tính tổng độ dài ba đường chéo chính $AD + BE + CF$ của lục giác đều $ABCDEF$ và so sánh tổng đó với chu vi của lục giác đều $ABCDEF$ cùng $2$ lần chu vi tam giác đều $MNP$.\n'
        '\\end{enumEX}'
        % (a, b, tikz)
    )

    diff_val = sum_3diag - 2 * cv_tri
    if diff_val > 0:
        comp_str = 'lớn hơn $2$ lần chu vi tam giác đều $MNP$ ($%s\\text{ cm}$) là $%s\\text{ cm}$.' % (2 * cv_tri, diff_val)
    elif diff_val < 0:
        comp_str = 'nhỏ hơn $2$ lần chu vi tam giác đều $MNP$ ($%s\\text{ cm}$) là $%s\\text{ cm}$.' % (2 * cv_tri, -diff_val)
    else:
        comp_str = 'bằng đúng $2$ lần chu vi tam giác đều $MNP$ ($%s\\text{ cm}$).' % (2 * cv_tri)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hình $(H_1)$ có tâm đối xứng là tâm $O$: khi quay nửa vòng quanh $O$, đường tròn tâm $O$ chồng khít lên chính nó và các đỉnh lục giác đều đổi chỗ theo cặp ($A \\leftrightarrow D$, $B \\leftrightarrow E$, $C \\leftrightarrow F$) nên cả hình $(H_1)$ chồng khít lên chính nó. Hình $(H_1)$ cũng có $6$ trục đối xứng là $3$ đường thẳng chứa các đường chéo chính và $3$ đường thẳng đi qua trung điểm các cặp cạnh đối.\\\\\n'
        'Hình $(H_2)$ không có tâm đối xứng: dù đường tròn tâm $I$ tự đối xứng qua $I$, nhưng khi quay tam giác đều $MNP$ nửa vòng quanh $I$, đỉnh $M$ ở phía trên quay xuống đối diện phía dưới, không trùng với vị trí tam giác ban đầu. Tuy nhiên $(H_2)$ có $3$ trục đối xứng (là $3$ trục đối xứng của tam giác đều $MNP$, đều đi qua tâm $I$).\n'
        '\\item Trong lục giác đều $ABCDEF$, ba đường chéo chính cắt nhau tại tâm đối xứng $O$ chia lục giác thành $6$ tam giác đều bằng nhau có cạnh bằng $%s\\text{ cm}$.\\\\\n'
        'Do đó mỗi đường chéo chính dài $AD = BE = CF = 2 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Tổng độ dài ba đường chéo chính là: $AD + BE + CF = 3 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Chu vi lục giác đều $ABCDEF$ là $6 \\cdot %s = %s\\text{ cm}$, bằng đúng tổng độ dài ba đường chéo chính.\\\\\n'
        'Chu vi tam giác đều $MNP$ là $3 \\cdot %s = %s\\text{ cm}$, nên tổng độ dài ba đường chéo chính %s\n'
        '\\end{enumEX}'
        % (a, a, 2 * a, 2 * a, sum_3diag, a, cv_hex, b, cv_tri, comp_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
