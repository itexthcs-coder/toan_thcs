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

def bt_dang17_p4_b4_c3_hh7(self):
    # Dạng 17 (Thực tế): Đường đi viên bi trên bàn bi-a hình chữ nhật
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_M = random.choice([35, 40, 45, 50, 55])
        goc_MNB = 90 - goc_M
        goc_PNC = goc_MNB
        goc_MNP = 180 - 2 * goc_MNB
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (0, 3);\n"
            "\\coordinate (B) at (5, 3);\n"
            "\\coordinate (C) at (5, 0);\n"
            "\\coordinate (D) at (0, 0);\n"
            "\\coordinate (M) at (2.8, 3);\n"
            "\\coordinate (N) at (5, 1.5);\n"
            "\\coordinate (P) at (2.8, 0);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n"
            "\\draw[line width=1pt] (M)--(N)--(P);\n"
            "\\fill (A) circle (1pt) node[above left] {$A$};\n"
            "\\fill (B) circle (1pt) node[above right] {$B$};\n"
            "\\fill (C) circle (1pt) node[below right] {$C$};\n"
            "\\fill (D) circle (1pt) node[below left] {$D$};\n"
            "\\fill (M) circle (1pt) node[above] {$M$};\n"
            "\\fill (N) circle (1pt) node[right] {$N$};\n"
            "\\fill (P) circle (1pt) node[below] {$P$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Trên một mặt bàn bi-a hình chữ nhật $ABCD$ (có $AB // CD$, $AD // BC$ và bốn góc tại các đỉnh đều bằng $90^\\circ$), một viên bi xuất phát từ điểm $M$ trên băng $AB$ bắn chéo tới chạm băng $BC$ tại điểm $N$ rồi bật lại chạm băng $CD$ tại điểm $P$. Theo quy luật phản xạ, đường bi đi và đường bi bật lại tạo với băng $BC$ hai góc bằng nhau là $\\widehat{MNB} = \\widehat{PNC}$. Biết rằng góc tạo bởi đường đi ban đầu với băng $AB$ là $\\widehat{BMN} = %s^\\circ$ (như hình vẽ).\\\\
            a) Tính số đo $\\widehat{MNB}$ và $\\widehat{PNC}$.\\\\
            b) Tính số đo góc tạo bởi đường bi đi và đường bi bật lại ($\\widehat{MNP}$) và góc chạm băng cuối cùng ($\\widehat{NPC}$).%s'''
            % (goc_M, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Xét tam giác $MBN$ vuông tại $B$ (vì $\\widehat{MBN} = 90^\\circ$), ta có:\\\\
            $\\widehat{MNB} = 90^\\circ - \\widehat{BMN} = 90^\\circ - %s^\\circ = %s^\\circ$.\\\\
            Theo quy luật phản xạ $\\widehat{MNB} = \\widehat{PNC}$, suy ra $\\widehat{PNC} = %s^\\circ$.
            \\item Vì điểm $N$ nằm trên đoạn thẳng $BC$ nên $\\widehat{MNB} + \\widehat{MNP} + \\widehat{PNC} = 180^\\circ$.\\\\
            Suy ra $\\widehat{MNP} = 180^\\circ - (%s^\\circ + %s^\\circ) = %s^\\circ$.\\\\
            Xét tam giác $NCP$ vuông tại $C$ (vì $\\widehat{NCP} = 90^\\circ$), ta có:\\\\
            $\\widehat{NPC} = 90^\\circ - \\widehat{PNC} = 90^\\circ - %s^\\circ = %s^\\circ$.
            \\end{enumEX}'''
            % (goc_M, goc_MNB, goc_PNC, goc_MNB, goc_PNC, goc_MNP, goc_PNC, goc_M)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang17_p4_b4_c3_hh7(None))
