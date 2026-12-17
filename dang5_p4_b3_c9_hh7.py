# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        if val == 0:
            return '0'
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%g' % round(val, 6))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    if isinstance(val, (Rational, frac)):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang5_p4_b3_c9_hh7(self):
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (4.4,0);\n'
        '\\coordinate (C) at (1.3,2.8);\n'
        '\\coordinate (M) at (1.7,0.7);\n'
        '\\coordinate (N) at (2.87,1.38);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(N) (M)--(B);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above] {$C$};\n'
        '\\fill (M) circle (1pt) node[above left] {$M$};\n'
        '\\fill (N) circle (1pt) node[above right] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho điểm $M$ nằm bên trong $\\Delta ABC$. Gọi $N$ là giao điểm của tia $AM$ và cạnh $BC$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item So sánh $MB$ với $MN + NB$, từ đó suy ra $MA + MB < NA + NB$.\n'
        '\\item So sánh $NA$ với $CA + CN$, từ đó suy ra $NA + NB < CA + CB$ và chứng minh $MA + MB < CA + CB$.\n'
        '\\item Từ kết quả câu b), hãy chứng minh $MA + MB + MC < AB + BC + CA$.\n'
        '\\end{enumEX}'
        % tikz
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Áp dụng bất đẳng thức tam giác cho $\\Delta MNB$, ta có $MB < MN + NB$.\\\\\n'
        'Cộng $MA$ vào hai vế của bất đẳng thức trên: $MA + MB < MA + MN + NB$.\\\\\n'
        'Vì điểm $M$ nằm bên trong $\\Delta ABC$ nên $M$ nằm giữa $A$ và $N$, do đó $MA + MN = NA$. Vậy $MA + MB < NA + NB$.\n'
        '\\item Áp dụng bất đẳng thức tam giác cho $\\Delta ANC$, ta có $NA < CA + CN$.\\\\\n'
        'Cộng $NB$ vào hai vế: $NA + NB < CA + CN + NB$.\\\\\n'
        'Vì $N$ thuộc cạnh $BC$ nên $CN + NB = CB$, suy ra $NA + NB < CA + CB$.\\\\\n'
        'Kết hợp với câu a) ta thu được $MA + MB < NA + NB < CA + CB$, vậy $MA + MB < CA + CB$.\n'
        '\\item Chứng minh hoàn toàn tương tự như câu a) và câu b) bằng cách kéo dài tia $BM$ cắt $AC$ và kéo dài tia $CM$ cắt $AB$, ta có:\\\\\\\\\n'
        '$MB + MC < AB + AC$ và $MC + MA < BC + BA$.\\\\\n'
        'Cộng vế theo vế ba bất đẳng thức $MA + MB < CA + CB$, $MB + MC < AB + AC$ và $MC + MA < BC + BA$, ta được:\\\\\\\\\n'
        '$2(MA + MB + MC) < 2(AB + BC + CA) \\Rightarrow MA + MB + MC < AB + BC + CA$.\n'
        '\\end{enumEX}'
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
