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

def bt_dang4_p4_b4_c3_hh7(self):
    # Dạng 4: Hai góc có cạnh tương ứng song song (một nhọn, một tù)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_nhon = random.choice([45, 50, 55, 60, 65, 70, 75])
        goc_tu = 180 - goc_nhon
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0, 0);\n"
            "\\coordinate (m) at (4.5, 0);\n"
            "\\coordinate (n) at (2.2, 3.0);\n"
            "\\coordinate (I) at (3.2, 2.2);\n"
            "\\coordinate (p) at (0.2, 2.2);\n"
            "\\coordinate (q) at (4.8, 4.38);\n"
            "\\coordinate (K) at (intersection of O--n and I--p);\n"
            "\\draw[line width=1pt] (O)--(m) node[right] {$m$};\n"
            "\\draw[line width=1pt] (O)--(n) node[above] {$n$};\n"
            "\\draw[line width=1pt] (I)--(p) node[left] {$p$};\n"
            "\\draw[line width=1pt] (I)--(q) node[above] {$q$};\n"
            "\\fill (O) circle (1pt) node[below left] {$O$};\n"
            "\\fill (I) circle (1pt) node[below right] {$I$};\n"
            "\\fill (K) circle (1pt) node[above left] {$K$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho góc nhọn $\\widehat{mOn} = %s^\\circ$ và góc tù $\\widehat{pIq}$ sao cho tia $Om$ song song và ngược chiều với tia $Ip$, tia $On$ song song và cùng chiều với tia $Iq$. Đường thẳng $On$ cắt tia $Ip$ tại $K$ (như hình vẽ).\\\\
            a) Chứng minh rằng $\\widehat{mOn} + \\widehat{pIq} = 180^\\circ$.\\\\
            b) Tính số đo $\\widehat{pIq}$.%s'''
            % (goc_nhon, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì $Om // Ip$ và hai tia $Om, Ip$ ngược chiều nên đường thẳng $On$ cắt hai đường thẳng song song $Om, Ip$ tại $O$ và $K$ tạo thành cặp góc so le trong bằng nhau: $\\widehat{pKO} = \\widehat{mOn}$.\\\\
            Mặt khác, $\\widehat{pKO}$ và $\\widehat{pKn}$ là hai góc kề bù nên: $\\widehat{pKO} + \\widehat{pKn} = 180^\\circ$.\\\\
            Suy ra $\\widehat{mOn} + \\widehat{pKn} = 180^\\circ$ $(1)$.\\\\
            Vì $On // Iq$ và hai tia $Kn, Iq$ cùng chiều nên đường thẳng $Ip$ cắt hai đường thẳng song song $On, Iq$ tạo thành cặp góc đồng vị bằng nhau: $\\widehat{pIq} = \\widehat{pKn}$ $(2)$.\\\\
            Từ $(1)$ và $(2)$ suy ra $\\widehat{mOn} + \\widehat{pIq} = 180^\\circ$.
            \\item Thay $\\widehat{mOn} = %s^\\circ$ vào hệ thức trên, ta được:\\\\
            $\\widehat{pIq} = 180^\\circ - %s^\\circ = %s^\\circ$.
            \\end{enumEX}'''
            % (goc_nhon, goc_nhon, goc_tu)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang4_p4_b4_c3_hh7(None))
