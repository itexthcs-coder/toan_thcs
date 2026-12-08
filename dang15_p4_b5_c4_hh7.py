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

def bt_dang15_p4_b5_c4_hh7(self):
    # Dạng 15: Tam giác có góc 120 độ và tia phân giác tạo thành tam giác đều
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        de = random.randint(3, 10)

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,2.2);\n'
            '\\coordinate (B) at (-3.8,0);\n'
            '\\coordinate (C) at (2.8,0.58);\n'
            '\\coordinate (D) at (-0.6,0.25);\n'
            '\\coordinate (E) at (-1.51,1.33);\n'
            '\\coordinate (F) at (1.13,1.55);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D) (D)--(E) (D)--(F) (E)--(F);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (E) circle (1pt) node[above left] {$E$};\n'
            '\\fill (F) circle (1pt) node[above right] {$F$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Tam giác} & \\textbf{Tính chất chứng minh} & \\textbf{Kết quả đạt được} \\\\ \\hline\n'
            '$\\triangle AED$ và $\\triangle AFD$ & Cạnh huyền - góc nhọn ($AD$ chung, $\\widehat{EAD} = \\widehat{FAD} = 60^\\circ$) & $DE = DF = %s\\text{ cm}$, $AE = AF$ \\\\ \\hline\n'
            '$\\triangle DEF$ & $DE = DF$ và $\\widehat{EDF} = 60^\\circ$ & $\\triangle DEF$ là tam giác đều \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % de

        noidungcauhoi = (
            'Cho tam giác $ABC$ có $\\widehat{BAC} = 120^\\circ$, tia phân giác $AD$ ($D \\in BC$). '
            'Từ $D$ kẻ $DE \\perp AB$ tại $E$ và $DF \\perp AC$ tại $F$. Biết $DE = %s\\text{ cm}$.\\\\*\n'
            'a) Chứng minh rằng $\\triangle AED = \\triangle AFD$, từ đó suy ra đường thẳng $AD$ là đường trung trực của đoạn thẳng $EF$.\\\\*\n'
            'b) Chứng minh rằng tam giác $DEF$ là tam giác đều và tính chu vi của tam giác $DEF$.\n%s'
        ) % (de, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $AD$ là tia phân giác của $\\widehat{BAC}$ nên $\\widehat{EAD} = \\widehat{FAD} = \\frac{\\widehat{BAC}}{2} = \\frac{120^\\circ}{2} = 60^\\circ$.\\\\*\n'
            'Xét hai tam giác vuông $AED$ (vuông tại $E$) và $AFD$ (vuông tại $F$) có:\\\\*\n'
            '- $AD$ là cạnh huyền chung;\\\\*\n'
            '- $\\widehat{EAD} = \\widehat{FAD} = 60^\\circ$ (chứng minh trên).\\\\*\n'
            'Vậy $\\triangle AED = \\triangle AFD$ (cạnh huyền - góc nhọn).\\\\*\n'
            'Suy ra $AE = AF$ và $DE = DF = %s\\text{ cm}$ (các cạnh tương ứng).\\\\*\n'
            'Vì $AE = AF$ nên điểm $A$ nằm trên đường trung trực của đoạn thẳng $EF$; vì $DE = DF$ nên điểm $D$ nằm trên đường trung trực của đoạn thẳng $EF$.\\\\*\n'
            'Do đó đường thẳng $AD$ là đường trung trực của đoạn thẳng $EF$.\n'
            '\\item Trong tam giác vuông $AED$, hai góc nhọn phụ nhau nên: $\\widehat{ADE} = 90^\\circ - \\widehat{EAD} = 90^\\circ - 60^\\circ = 30^\\circ$.\\\\*\n'
            'Tương tự, trong tam giác vuông $AFD$, ta có: $\\widehat{ADF} = 90^\\circ - \\widehat{FAD} = 90^\\circ - 60^\\circ = 30^\\circ$.\\\\*\n'
            'Vì tia $DA$ nằm giữa hai tia $DE$ và $DF$ nên: $\\widehat{EDF} = \\widehat{ADE} + \\widehat{ADF} = 30^\\circ + 30^\\circ = 60^\\circ$.\\\\*\n'
            'Xét $\\triangle DEF$ có $DE = DF$ nên tam giác $DEF$ cân tại $D$, lại có $\\widehat{EDF} = 60^\\circ$ nên tam giác $DEF$ là tam giác đều.\\\\*\n'
            'Chu vi của tam giác đều $DEF$ là: $C_{\\triangle DEF} = 3 \\cdot DE = 3 \\cdot %s = %s\\text{ cm}$.\n'
            '\\end{enumEX}'
        ) % (bang_tom_tat, de, de, 3 * de)

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
