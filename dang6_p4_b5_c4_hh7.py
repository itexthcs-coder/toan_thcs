# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

def bt_dang6_p4_b5_c4_hh7(self):
    # Dạng 6: Điểm nằm trên đường trung trực tạo với hai mút một góc 60 độ và điểm đối xứng ngoài
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        goc_amd = random.choice([10, 15, 20, 25])
        goc_dmc = 60 + 2 * goc_amd
        goc_day_mcd = (180 - goc_dmc) // 2
        ab = random.randint(4, 10)
        ad = random.randint(2, 5)

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A) at (-1.8,0);\n'
            '\\coordinate (B) at (1.8,0);\n'
            '\\coordinate (D) at (-3.1,0);\n'
            '\\coordinate (C) at (3.1,0);\n'
            '\\coordinate (M) at (0,3.118);\n'
            '\\coordinate (d1) at (0,-0.8);\n'
            '\\coordinate (d2) at (0,4.0);\n'
            '\\draw[line width=1pt] (D)--(C) (d1)--(d2) (M)--(A) (M)--(B) (M)--(D) (M)--(C);\n'
            '\\fill (O) circle (1pt) node[below right] {$O$};\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (M) circle (1pt) node[above right] {$M$};\n'
            '\\node[right] at (d2) {$d$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Tam giác} & \\textbf{Yếu tố bằng nhau} & \\textbf{Kết luận} \\\\ \\hline\n'
            '$\\triangle MAB$ & $MA = MB$ ($M \\in d$), $\\widehat{AMB} = 60^\\circ$ & $\\triangle MAB$ đều, $MA = MB = %s\\text{ cm}$ \\\\ \\hline\n'
            '$\\triangle MAD$ và $\\triangle MBC$ & $MA = MB$, $\\widehat{MAD} = \\widehat{MBC} = 120^\\circ$, $AD = BC = %s\\text{ cm}$ & $\\triangle MAD = \\triangle MBC$ (c.g.c) \\\\ \\hline\n'
            '$\\triangle MCD$ & $MD = MC$, $\\widehat{DMC} = %s^\\circ$ & $\\triangle MCD$ cân tại $M$, $\\widehat{MDC} = \\widehat{MCD} = %s^\\circ$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (ab, ad, goc_dmc, goc_day_mcd)

        noidungcauhoi = (
            'Cho đoạn thẳng $AB = %s\\text{ cm}$ có đường trung trực $d$ cắt $AB$ tại $O$. '
            'Lấy điểm $M$ thuộc $d$ sao cho $\\widehat{AMB} = 60^\\circ$. '
            'Trên tia đối của tia $OA$ lấy điểm $D$ và trên tia đối của tia $OB$ lấy điểm $C$ sao cho $AD = BC = %s\\text{ cm}$.\\\\*\n'
            'a) Chứng minh rằng tam giác $MAB$ là tam giác đều và tính độ dài đoạn thẳng $MA$.\\\\*\n'
            'b) Chứng minh rằng tam giác $MCD$ cân tại $M$. Biết $\\widehat{AMD} = %s^\\circ$, hãy tính số đo các góc của tam giác $MCD$.\n%s'
        ) % (ab, ad, goc_amd, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì điểm $M$ nằm trên đường trung trực $d$ của đoạn thẳng $AB$ nên $MA = MB$.\\\\*\n'
            'Suy ra tam giác $MAB$ cân tại $M$.\\\\*\n'
            'Lại có $\\widehat{AMB} = 60^\\circ$ nên tam giác $MAB$ là tam giác đều.\\\\*\n'
            'Do đó $MA = MB = AB = %s\\text{ cm}$ và $\\widehat{MAB} = \\widehat{MBA} = 60^\\circ$.\n'
            '\\item Vì $D$ thuộc tia đối của tia $OA$ nên $\\widehat{MAD}$ kề bù với $\\widehat{MAB}$, suy ra:\\\\*\n'
            '$\\widehat{MAD} = 180^\\circ - \\widehat{MAB} = 180^\\circ - 60^\\circ = 120^\\circ$.\\\\*\n'
            'Tương tự, $C$ thuộc tia đối của tia $OB$ nên $\\widehat{MBC}$ kề bù với $\\widehat{MBA}$, suy ra:\\\\*\n'
            '$\\widehat{MBC} = 180^\\circ - \\widehat{MBA} = 180^\\circ - 60^\\circ = 120^\\circ$.\\\\*\n'
            'Xét $\\triangle MAD$ và $\\triangle MBC$ có:\\\\*\n'
            '- $MA = MB$ (chứng minh trên);\\\\*\n'
            '- $\\widehat{MAD} = \\widehat{MBC} = 120^\\circ$;\\\\*\n'
            '- $AD = BC = %s\\text{ cm}$ (theo giả thiết).\\\\*\n'
            'Vậy $\\triangle MAD = \\triangle MBC$ (c.g.c).\\\\*\n'
            'Suy ra $MD = MC$ (hai cạnh tương ứng) và $\\widehat{BMC} = \\widehat{AMD} = %s^\\circ$ (hai góc tương ứng).\\\\*\n'
            'Vì $MD = MC$ nên tam giác $MCD$ cân tại $M$.\\\\*\n'
            'Ta có $\\widehat{DMC} = \\widehat{DMA} + \\widehat{AMB} + \\widehat{BMC} = %s^\\circ + 60^\\circ + %s^\\circ = %s^\\circ$.\\\\*\n'
            'Trong $\\triangle MCD$ cân tại $M$, hai góc ở đáy bằng nhau nên:\\\\*\n'
            '$\\widehat{MDC} = \\widehat{MCD} = \\frac{180^\\circ - %s^\\circ}{2} = %s^\\circ$.\n'
            '\\end{enumEX}'
        ) % (
            bang_tom_tat,
            ab, ad, goc_amd,
            goc_amd, goc_amd, goc_dmc,
            goc_dmc, goc_day_mcd
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
