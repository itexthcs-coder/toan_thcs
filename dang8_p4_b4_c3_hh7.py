# -*- coding: utf-8 -*-
"""
Created on Sun Dec 06 15:33:00 2026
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
from fractions import Fraction as frac
from random import randint, choice, shuffle
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def bt_dang8_p4_b4_c3_hh7(self):
    # Dạng 8: Chứng minh tính chất góc ngoài của tam giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        gocN = random.choice([45, 50, 55, 60, 65])
        gocP = random.choice([35, 40, 45, 50, 55])
        goc_ngoai = gocN + gocP
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (N) at (0, 0);\n"
            "\\coordinate (P) at (4.5, 0);\n"
            "\\coordinate (M) at (1.5, 2.2);\n"
            "\\coordinate (x) at (2.5, 3.67);\n"
            "\\coordinate (t) at (4.8, 2.2);\n"
            "\\draw[line width=1pt] (N)--(P)--(M)--cycle;\n"
            "\\draw[line width=1pt] (M)--(x) node[above] {$x$};\n"
            "\\draw[line width=1pt] (M)--(t) node[right] {$t$};\n"
            "\\fill (M) circle (1pt) node[above left] {$M$};\n"
            "\\fill (N) circle (1pt) node[below left] {$N$};\n"
            "\\fill (P) circle (1pt) node[below right] {$P$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho tam giác $MNP$, vẽ tia đối $Mx$ của tia $MN$. Qua $M$ kẻ tia $Mt$ song song với $NP$ sao cho tia $Mt$ nằm trong góc $\\widehat{xMP}$ (như hình vẽ).\\\\
            a) Chứng minh rằng $\\widehat{xMP} = \\widehat{MNP} + \\widehat{MPN}$.\\\\
            b) Tính số đo $\\widehat{xMP}$ biết $\\widehat{MNP} = %s^\\circ$ và $\\widehat{MPN} = %s^\\circ$.%s'''
            % (gocN, gocP, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì tia $Mt$ nằm trong góc $\\widehat{xMP}$ nên: $\\widehat{xMP} = \\widehat{xMt} + \\widehat{tMP}$ $(1)$.\\\\
            Vì $Mt // NP$ nên:\\\\
            - Đường thẳng $Nx$ cắt hai đường thẳng song song $Mt$ và $NP$ tạo thành cặp góc đồng vị bằng nhau: $\\widehat{xMt} = \\widehat{MNP}$ $(2)$.\\\\
            - Đường thẳng $MP$ cắt hai đường thẳng song song $Mt$ và $NP$ tạo thành cặp góc so le trong bằng nhau: $\\widehat{tMP} = \\widehat{MPN}$ $(3)$.\\\\
            Thay $(2)$ và $(3)$ vào $(1)$, ta được: $\\widehat{xMP} = \\widehat{MNP} + \\widehat{MPN}$.
            \\item Thay số vào hệ thức trên, ta được: $\\widehat{xMP} = %s^\\circ + %s^\\circ = %s^\\circ$.
            \\end{enumEX}'''
            % (gocN, gocP, goc_ngoai)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang8_p4_b4_c3_hh7(None))
