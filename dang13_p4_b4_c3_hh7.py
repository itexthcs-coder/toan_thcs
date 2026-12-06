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

def bt_dang13_p4_b4_c3_hh7(self):
    # Dạng 13: Chứng minh tia đối là tia phân giác từ tổng ba góc quanh một điểm
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_nua = random.choice([45, 50, 55, 60, 65])
        goc_BOC = 2 * goc_nua
        goc_AOB = 180 - goc_nua
        goc_COA = 180 - goc_nua
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (2.5, 1.8);\n"
            "\\coordinate (A) at (0, 1.8);\n"
            "\\coordinate (D) at (5, 1.8);\n"
            "\\coordinate (B) at (4.2, 3.2);\n"
            "\\coordinate (C) at (4.2, 0.4);\n"
            "\\draw[line width=1pt] (A)--(O)--(B);\n"
            "\\draw[line width=1pt] (O)--(C);\n"
            "\\draw[line width=1pt, dashed] (O)--(D) node[right] {$D$};\n"
            "\\node[left] at (A) {$A$};\n"
            "\\node[above right] at (B) {$B$};\n"
            "\\node[below right] at (C) {$C$};\n"
            "\\fill (O) circle (1pt) node[above left] {$O$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho ba tia chung gốc $OA, OB, OC$ không có hai tia nào đối nhau sao cho $\\widehat{AOB} = %s^\\circ$, $\\widehat{BOC} = %s^\\circ$ và $\\widehat{COA} = %s^\\circ$. Gọi $OD$ là tia đối của tia $OA$ và tia $OD$ nằm trong góc $\\widehat{BOC}$ (như hình vẽ).\\\\
            a) Tính số đo $\\widehat{BOD}$ và $\\widehat{COD}$.\\\\
            b) Chứng minh rằng tia $OD$ là tia phân giác của $\\widehat{BOC}$.%s'''
            % (goc_AOB, goc_BOC, goc_COA, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì $OD$ là tia đối của tia $OA$ nên $\\widehat{AOB}$ và $\\widehat{BOD}$ là hai góc kề bù.\\\\
            Do đó: $\\widehat{AOB} + \\widehat{BOD} = 180^\\circ \\Rightarrow \\widehat{BOD} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
            Tương tự, $\\widehat{COA}$ và $\\widehat{COD}$ là hai góc kề bù nên:\\\\
            $\\widehat{COA} + \\widehat{COD} = 180^\\circ \\Rightarrow \\widehat{COD} = 180^\\circ - %s^\\circ = %s^\\circ$.
            \\item Từ kết quả câu a), ta thấy $\\widehat{BOD} = \\widehat{COD}$ (cùng bằng $%s^\\circ$).\\\\
            Mặt khác, theo giả thiết tia $OD$ nằm trong góc $\\widehat{BOC}$.\\\\
            Vậy tia $OD$ là tia phân giác của $\\widehat{BOC}$.
            \\end{enumEX}'''
            % (goc_AOB, goc_nua, goc_COA, goc_nua, goc_nua)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang13_p4_b4_c3_hh7(None))
