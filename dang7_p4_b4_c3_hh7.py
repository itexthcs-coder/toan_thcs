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

def bt_dang7_p4_b4_c3_hh7(self):
    # Dạng 7: Chứng minh tổng ba góc trong một tam giác bằng 180 độ nhờ kẻ đường song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        gocB = random.choice([45, 50, 55, 60, 65])
        gocC = random.choice([40, 50, 60, 70])
        gocA = 180 - gocB - gocC
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (B) at (0, 0);\n"
            "\\coordinate (C) at (4.5, 0);\n"
            "\\coordinate (A) at (1.6, 2.5);\n"
            "\\coordinate (x) at (-0.5, 2.5);\n"
            "\\coordinate (y) at (4.5, 2.5);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n"
            "\\draw[line width=1pt] (x)--(y) node[right] {$y$};\n"
            "\\node[left] at (x) {$x$};\n"
            "\\fill (A) circle (1pt) node[above] {$A$};\n"
            "\\fill (B) circle (1pt) node[below left] {$B$};\n"
            "\\fill (C) circle (1pt) node[below right] {$C$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho tam giác $ABC$. Qua đỉnh $A$, kẻ đường thẳng $xy$ song song với cạnh $BC$ sao cho tia $Ax$ và điểm $B$ nằm cùng phía đối với đường thẳng $AC$ (như hình vẽ).\\\\
            a) Vận dụng tính chất của hai đường thẳng song song và góc bẹt, hãy chứng minh định lí: $\\widehat{BAC} + \\widehat{ABC} + \\widehat{ACB} = 180^\\circ$.\\\\
            b) Áp dụng kết quả trên, tính số đo $\\widehat{BAC}$ khi biết $\\widehat{ABC} = %s^\\circ$ và $\\widehat{ACB} = %s^\\circ$.%s'''
            % (gocB, gocC, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì đường thẳng $xy // BC$ nên:\\\\
            - Đường thẳng $AB$ cắt hai đường thẳng song song $xy$ và $BC$ tạo thành cặp góc so le trong bằng nhau: $\\widehat{xAB} = \\widehat{ABC}$ $(1)$.\\\\
            - Đường thẳng $AC$ cắt hai đường thẳng song song $xy$ và $BC$ tạo thành cặp góc so le trong bằng nhau: $\\widehat{yAC} = \\widehat{ACB}$ $(2)$.\\\\
            Mặt khác, vì $Ax$ và $Ay$ là hai tia đối nhau nên: $\\widehat{xAB} + \\widehat{BAC} + \\widehat{yAC} = 180^\\circ$ $(3)$.\\\\
            Thay $(1)$ và $(2)$ vào $(3)$, ta được: $\\widehat{ABC} + \\widehat{BAC} + \\widehat{ACB} = 180^\\circ$.
            \\item Áp dụng định lí vừa chứng minh, ta có:\\\\
            $\\widehat{BAC} = 180^\\circ - (\\widehat{ABC} + \\widehat{ACB}) = 180^\\circ - (%s^\\circ + %s^\\circ) = %s^\\circ$.
            \\end{enumEX}'''
            % (gocB, gocC, gocA)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang7_p4_b4_c3_hh7(None))
