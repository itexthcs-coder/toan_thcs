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

def bt_dang14_p4_b5_c4_hh7(self):
    # Dạng 14: Hai tam giác vuông cân dựng ra phía ngoài tam giác cân và trung điểm cạnh đáy
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        goc_a = random.choice([40, 50, 60, 70, 80])
        goc_day = (180 - goc_a) // 2
        goc_mbd = goc_day + 90
        bd = random.randint(4, 10)
        mc = random.randint(3, 8)
        bc = 2 * mc

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (-2,0);\n'
            '\\coordinate (C) at (2,0);\n'
            '\\coordinate (M) at (0,0);\n'
            '\\coordinate (A) at (0,2.8);\n'
            '\\coordinate (D) at (-4.8,2.0);\n'
            '\\coordinate (E) at (4.8,2.0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(B)--(D)--cycle (A)--(C)--(E)--cycle (A)--(M) (M)--(D) (M)--(E);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\fill (D) circle (1pt) node[left] {$D$};\n'
            '\\fill (E) circle (1pt) node[right] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp tam giác} & \\textbf{Yếu tố bằng nhau} & \\textbf{Hệ quả suy ra} \\\\ \\hline\n'
            '$\\triangle MBD$ và $\\triangle MCE$ & $MB = MC = %s\\text{ cm}$, $\\widehat{MBD} = \\widehat{MCE} = %s^\\circ$, $BD = CE = %s\\text{ cm}$ & $\\triangle MBD = \\triangle MCE$ (c.g.c) \\\\ \\hline\n'
            'Đường trung trực $BC$ & $AB = AC$ và $MD = ME$ & $AM$ là đường trung trực của $BC$ và $DE$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (mc, goc_mbd, bd)

        noidungcauhoi = (
            'Cho tam giác $ABC$ cân tại $A$ có $\\widehat{BAC} = %s^\\circ$ và cạnh đáy $BC = %s\\text{ cm}$. '
            'Dựng ra phía ngoài tam giác $ABC$ hai tam giác vuông cân $ABD$ (vuông tại $B$) và $ACE$ (vuông tại $C$) với $BD = CE = %s\\text{ cm}$. '
            'Gọi $M$ là trung điểm của cạnh $BC$.\\\\*\n'
            'a) Chứng minh rằng đường thẳng $AM$ là đường trung trực của đoạn thẳng $BC$ và tính số đo góc $MBD$.\\\\*\n'
            'b) Chứng minh rằng $\\triangle MBD = \\triangle MCE$, từ đó suy ra tam giác $MDE$ cân tại $M$ và $AM \\perp DE$.\n%s'
        ) % (goc_a, bc, bd, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $\\triangle ABC$ cân tại $A$ nên $AB = AC$. Do đó điểm $A$ nằm trên đường trung trực của đoạn thẳng $BC$.\\\\*\n'
            'Vì $M$ là trung điểm của $BC$ nên $MB = MC = \\frac{BC}{2} = \\frac{%s}{2} = %s\\text{ cm}$. Do đó điểm $M$ cũng nằm trên đường trung trực của đoạn thẳng $BC$.\\\\*\n'
            'Vậy đường thẳng $AM$ là đường trung trực của đoạn thẳng $BC$ (suy ra $AM \\perp BC$).\\\\*\n'
            'Trong $\\triangle ABC$ cân tại $A$ có $\\widehat{BAC} = %s^\\circ$, hai góc ở đáy bằng nhau nên:\\\\*\n'
            '$\\widehat{ABC} = \\widehat{ACB} = \\frac{180^\\circ - %s^\\circ}{2} = %s^\\circ$.\\\\*\n'
            'Vì $\\triangle ABD$ vuông tại $B$ nên $\\widehat{ABD} = 90^\\circ$. Do tia $BA$ nằm giữa hai tia $BM$ và $BD$ nên:\\\\*\n'
            '$\\widehat{MBD} = \\widehat{ABC} + \\widehat{ABD} = %s^\\circ + 90^\\circ = %s^\\circ$.\n'
            '\\item Tương tự, $\\widehat{MCE} = \\widehat{ACB} + \\widehat{ACE} = %s^\\circ + 90^\\circ = %s^\\circ$.\\\\*\n'
            'Xét $\\triangle MBD$ và $\\triangle MCE$ có:\\\\*\n'
            '- $MB = MC = %s\\text{ cm}$ (chứng minh trên);\\\\*\n'
            '- $\\widehat{MBD} = \\widehat{MCE} = %s^\\circ$ (chứng minh trên);\\\\*\n'
            '- $BD = CE = %s\\text{ cm}$ (theo giả thiết).\\\\*\n'
            'Vậy $\\triangle MBD = \\triangle MCE$ (c.g.c), suy ra $MD = ME$ (hai cạnh tương ứng) và $\\widehat{BMD} = \\widehat{CME}$.\\\\*\n'
            'Do $MD = ME$ nên tam giác $MDE$ cân tại $M$.\\\\*\n'
            'Ta có $\\widehat{AMD} = 90^\\circ - \\widehat{BMD}$ và $\\widehat{AME} = 90^\\circ - \\widehat{CME}$, suy ra $\\widehat{AMD} = \\widehat{AME}$.\\\\*\n'
            'Xét $\\triangle AMD$ và $\\triangle AME$ có $MD = ME$, $\\widehat{AMD} = \\widehat{AME}$, $AM$ chung nên $\\triangle AMD = \\triangle AME$ (c.g.c).\\\\*\n'
            'Suy ra $AD = AE$. Vì $AD = AE$ và $MD = ME$ nên $AM$ là đường trung trực của đoạn thẳng $DE$, hay $AM \\perp DE$.\n'
            '\\end{enumEX}'
        ) % (
            bang_tom_tat,
            bc, mc,
            goc_a, goc_a, goc_day,
            goc_day, goc_mbd,
            goc_day, goc_mbd,
            mc, goc_mbd, bd
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
