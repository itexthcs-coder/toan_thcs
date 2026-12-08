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

def bt_dang9_p4_b5_c4_hh7(self):
    # Dạng 9: Tính chất bắc cầu của đường trung trực trên đoạn thẳng nối hai trung điểm
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        ac = random.choice([6, 8, 10, 12, 14])
        ad = random.choice([5, 7, 9, 11])
        am = ac // 2

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (-2.4,0);\n'
            '\\coordinate (B) at (2.4,0);\n'
            '\\coordinate (C) at (0,2.2);\n'
            '\\coordinate (D) at (0,-1.8);\n'
            '\\coordinate (M) at (-1.2,1.1);\n'
            '\\coordinate (N) at (1.2,1.1);\n'
            '\\draw[line width=1pt] (A)--(C)--(B)--(D)--cycle (A)--(B) (C)--(D) (M)--(N);\n'
            '\\fill (A) circle (1pt) node[left] {$A$};\n'
            '\\fill (B) circle (1pt) node[right] {$B$};\n'
            '\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below right] {$D$};\n'
            '\\fill (M) circle (1pt) node[above left] {$M$};\n'
            '\\fill (N) circle (1pt) node[above right] {$N$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Điểm} & \\textbf{Tính chất cách đều} & \\textbf{Vị trí đối với $MN$} \\\\ \\hline\n'
            'Điểm $C$ & $CM = \\frac{AC}{2} = %s\\text{ cm}$, $CN = \\frac{BC}{2} = %s\\text{ cm} \\Rightarrow CM = CN$ & $C$ thuộc đường trung trực của $MN$ \\\\ \\hline\n'
            'Điểm $D$ & $\\triangle DAM = \\triangle DBN$ (c.g.c) $\\Rightarrow DM = DN$ & $D$ thuộc đường trung trực của $MN$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (am, am)

        noidungcauhoi = (
            'Cho đoạn thẳng $AB$ và hai điểm $C, D$ nằm ở hai nửa mặt phẳng đối nhau bờ $AB$ sao cho $CA = CB = %s\\text{ cm}$ và $DA = DB = %s\\text{ cm}$. '
            'Gọi $M, N$ lần lượt là trung điểm của các đoạn thẳng $AC$ và $BC$.\\\\*\n'
            'a) Chứng minh rằng đường thẳng $CD$ là đường trung trực của đoạn thẳng $AB$ và tính độ dài $CM, CN$.\\\\*\n'
            'b) Chứng minh rằng $\\triangle DAM = \\triangle DBN$, từ đó suy ra đường thẳng $CD$ cũng là đường trung trực của đoạn thẳng $MN$.\n%s'
        ) % (ac, ad, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $CA = CB$ nên điểm $C$ nằm trên đường trung trực của đoạn thẳng $AB$.\\\\*\n'
            'Vì $DA = DB$ nên điểm $D$ nằm trên đường trung trực của đoạn thẳng $AB$.\\\\*\n'
            'Qua hai điểm phân biệt $C$ và $D$ chỉ xác định một đường thẳng duy nhất nên đường thẳng $CD$ là đường trung trực của đoạn thẳng $AB$.\\\\*\n'
            'Vì $M$ là trung điểm của $AC$ và $N$ là trung điểm của $BC$ nên:\\\\*\n'
            '$CM = AM = \\frac{AC}{2} = \\frac{%s}{2} = %s\\text{ cm}$;\\\\*\n'
            '$CN = BN = \\frac{BC}{2} = \\frac{%s}{2} = %s\\text{ cm}$.\n'
            '\\item Vì $\\triangle CAB$ cân tại $C$ ($CA = CB$) nên $\\widehat{CAB} = \\widehat{CBA}$.\\\\*\n'
            'Tương tự, $\\triangle DAB$ cân tại $D$ ($DA = DB$) nên $\\widehat{DAB} = \\widehat{DBA}$.\\\\*\n'
            'Vì tia $AB$ nằm giữa hai tia $AC, AD$ và tia $BA$ nằm giữa hai tia $BC, BD$ nên:\\\\*\n'
            '$\\widehat{DAM} = \\widehat{CAB} + \\widehat{DAB} = \\widehat{CBA} + \\widehat{DBA} = \\widehat{DBN}$.\\\\*\n'
            'Xét $\\triangle DAM$ và $\\triangle DBN$ có:\\\\*\n'
            '- $DA = DB = %s\\text{ cm}$ (theo giả thiết);\\\\*\n'
            '- $\\widehat{DAM} = \\widehat{DBN}$ (chứng minh trên);\\\\*\n'
            '- $AM = BN = %s\\text{ cm}$ (chứng minh trên).\\\\*\n'
            'Vậy $\\triangle DAM = \\triangle DBN$ (c.g.c), suy ra $DM = DN$ (hai cạnh tương ứng).\\\\*\n'
            'Ta có $CM = CN$ nên $C$ thuộc đường trung trực của đoạn thẳng $MN$; $DM = DN$ nên $D$ thuộc đường trung trực của đoạn thẳng $MN$.\\\\*\n'
            'Vậy đường thẳng $CD$ là đường trung trực của đoạn thẳng $MN$.\n'
            '\\end{enumEX}'
        ) % (bang_tom_tat, ac, am, ac, am, ad, am)

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
