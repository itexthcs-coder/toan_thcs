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

def bt_dang2_p4_b5_c4_hh7(self):
    # Dạng 2: Đường thẳng đi qua giao điểm hai đường phân giác đáy và song song với cạnh đáy
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        doan_ben = random.randint(2, 8)
        ad = random.randint(3, 9)
        ab = ad + doan_ben
        de = 2 * doan_ben
        goc_day = random.choice([50, 56, 60, 64, 70, 72])
        goc_pg = goc_day // 2

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (4.6,0);\n'
            '\\coordinate (A) at (2.3,3.6);\n'
            '\\coordinate (I) at (2.3,1.25);\n'
            '\\coordinate (D) at (1.5,1.25);\n'
            '\\coordinate (E) at (3.1,1.25);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (D)--(E) (B)--(I) (C)--(I);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (I) circle (1pt) node[below] {$I$};\n'
            '\\fill (D) circle (1pt) node[left] {$D$};\n'
            '\\fill (E) circle (1pt) node[right] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Tam giác} & \\textbf{Cặp góc bằng nhau} & \\textbf{Tính chất suy ra} \\\\ \\hline\n'
            '$\\triangle BDI$ & $\\widehat{DBI} = \\widehat{DIB} = %s^\\circ$ & Cân tại $D \\Rightarrow DI = DB = %s\\text{ cm}$ \\\\ \\hline\n'
            '$\\triangle CEI$ & $\\widehat{ECI} = \\widehat{EIC} = %s^\\circ$ & Cân tại $E \\Rightarrow EI = EC = %s\\text{ cm}$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (goc_pg, doan_ben, goc_pg, doan_ben)

        noidungcauhoi = (
            'Cho tam giác $ABC$ cân tại $A$ có $\\widehat{B} = %s^\\circ$ và cạnh bên $AB = %s\\text{ cm}$. '
            'Các tia phân giác của góc $B$ và góc $C$ cắt nhau tại $I$. '
            'Qua $I$ kẻ đường thẳng song song với $BC$, cắt $AB$ tại $D$ và cắt $AC$ tại $E$.\\\\*\n'
            'a) Chứng minh rằng $\\triangle BDI$ và $\\triangle CEI$ là các tam giác cân.\\\\*\n'
            'b) Biết $AD = %s\\text{ cm}$, hãy chứng minh $DE = BD + CE$ và tính độ dài đoạn thẳng $DE$.\n%s'
        ) % (goc_day, ab, ad, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $BI$ là tia phân giác của $\\widehat{ABC}$ nên $\\widehat{DBI} = \\widehat{IBC} = \\frac{\\widehat{ABC}}{2} = \\frac{%s^\\circ}{2} = %s^\\circ$.\\\\*\n'
            'Vì $DE // BC$ nên $\\widehat{DIB} = \\widehat{IBC} = %s^\\circ$ (hai góc so le trong).\\\\*\n'
            'Suy ra $\\widehat{DBI} = \\widehat{DIB} = %s^\\circ$. Do đó tam giác $BDI$ cân tại $D$.\\\\*\n'
            'Tương tự, vì tam giác $ABC$ cân tại $A$ nên $\\widehat{ACB} = \\widehat{ABC} = %s^\\circ$.\\\\*\n'
            'Vì $CI$ là tia phân giác của $\\widehat{ACB}$ nên $\\widehat{ECI} = \\widehat{ICB} = \\frac{\\widehat{ACB}}{2} = %s^\\circ$.\\\\*\n'
            'Vì $DE // BC$ nên $\\widehat{EIC} = \\widehat{ICB} = %s^\\circ$ (hai góc so le trong).\\\\*\n'
            'Suy ra $\\widehat{ECI} = \\widehat{EIC} = %s^\\circ$. Do đó tam giác $CEI$ cân tại $E$.\n'
            '\\item Vì $\\triangle BDI$ cân tại $D$ nên $DI = BD$.\\\\*\n'
            'Vì $\\triangle CEI$ cân tại $E$ nên $EI = CE$.\\\\*\n'
            'Do điểm $I$ nằm giữa hai điểm $D$ và $E$ nên: $DE = DI + EI = BD + CE$.\\\\*\n'
            'Ta có $BD = AB - AD = %s - %s = %s\\text{ cm}$.\\\\*\n'
            'Vì $\\triangle ABC$ cân tại $A$ nên $AC = AB = %s\\text{ cm}$.\\\\*\n'
            'Ta lại có $\\widehat{ADE} = \\widehat{ABC} = %s^\\circ$ và $\\widehat{AED} = \\widehat{ACB} = %s^\\circ$ (đồng vị), suy ra $\\triangle ADE$ cân tại $A$, nên $AE = AD = %s\\text{ cm}$.\\\\*\n'
            'Do đó $CE = AC - AE = %s - %s = %s\\text{ cm}$.\\\\*\n'
            'Vậy $DE = BD + CE = %s + %s = %s\\text{ cm}$.\n'
            '\\end{enumEX}'
        ) % (
            bang_tom_tat,
            goc_day, goc_pg, goc_pg, goc_pg,
            goc_day, goc_pg, goc_pg, goc_pg,
            ab, ad, doan_ben, ab,
            goc_day, goc_day, ad,
            ab, ad, doan_ben,
            doan_ben, doan_ben, de
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
