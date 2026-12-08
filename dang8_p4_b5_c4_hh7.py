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

def bt_dang8_p4_b5_c4_hh7(self):
    # Dạng 8: Đường trung trực của hai cạnh cắt cạnh đối diện trong tam giác có góc tù
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        goc_a = random.choice([110, 115, 120, 125, 130, 135])
        goc_dae = 2 * goc_a - 180
        bc = random.randint(9, 18)

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (5.4,0);\n'
            '\\coordinate (A) at (2.2,1.4);\n'
            '\\coordinate (D) at (1.55,0);\n'
            '\\coordinate (E) at (3.49,0);\n'
            '\\coordinate (d1_a) at (0.5,1.2);\n'
            '\\coordinate (d1_b) at (1.8,-0.4);\n'
            '\\coordinate (d2_a) at (4.3,1.2);\n'
            '\\coordinate (d2_b) at (3.3,-0.4);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D) (A)--(E) (d1_a)--(d1_b) (d2_a)--(d2_b);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (E) circle (1pt) node[below] {$E$};\n'
            '\\node[above left] at (d1_a) {$d_1$};\n'
            '\\node[above right] at (d2_a) {$d_2$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Đường trung trực} & \\textbf{Tính chất cách đều} & \\textbf{Hệ quả góc và cạnh} \\\\ \\hline\n'
            '$d_1$ của $AB$ ($D \\in d_1$) & $DA = DB$ & $\\triangle ABD$ cân tại $D \\Rightarrow \\widehat{DAB} = \\widehat{B}$ \\\\ \\hline\n'
            '$d_2$ của $AC$ ($E \\in d_2$) & $EA = EC$ & $\\triangle ACE$ cân tại $E \\Rightarrow \\widehat{EAC} = \\widehat{C}$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ có góc tù $\\widehat{BAC} = %s^\\circ$ và cạnh $BC = %s\\text{ cm}$. '
            'Đường trung trực $d_1$ của cạnh $AB$ và đường trung trực $d_2$ của cạnh $AC$ lần lượt cắt cạnh $BC$ tại $D$ và $E$.\\\\*\n'
            'a) Chứng minh rằng tam giác $ABD$ và tam giác $ACE$ là các tam giác cân, từ đó tính chu vi của tam giác $ADE$.\\\\*\n'
            'b) Tính số đo góc $DAE$.\n%s'
        ) % (goc_a, bc, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $D$ nằm trên đường trung trực $d_1$ của đoạn thẳng $AB$ nên $DA = DB$, suy ra tam giác $ABD$ cân tại $D$.\\\\*\n'
            'Vì $E$ nằm trên đường trung trực $d_2$ của đoạn thẳng $AC$ nên $EA = EC$, suy ra tam giác $ACE$ cân tại $E$.\\\\*\n'
            'Chu vi của tam giác $ADE$ là: $C_{\\triangle ADE} = AD + DE + AE$.\\\\*\n'
            'Thay $AD = BD$ và $AE = EC$, ta được: $C_{\\triangle ADE} = BD + DE + EC = BC = %s\\text{ cm}$.\n'
            '\\item Trong $\\triangle ABC$ có tổng ba góc bằng $180^\\circ$, suy ra:\\\\*\n'
            '$\\widehat{B} + \\widehat{C} = 180^\\circ - \\widehat{BAC} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\*\n'
            'Vì $\\triangle ABD$ cân tại $D$ nên $\\widehat{DAB} = \\widehat{B}$.\\\\*\n'
            'Vì $\\triangle ACE$ cân tại $E$ nên $\\widehat{EAC} = \\widehat{C}$.\\\\*\n'
            'Do đó $\\widehat{DAB} + \\widehat{EAC} = \\widehat{B} + \\widehat{C} = %s^\\circ$.\\\\*\n'
            'Vì hai tia $AD, AE$ nằm giữa hai tia $AB, AC$ nên:\\\\*\n'
            '$\\widehat{DAE} = \\widehat{BAC} - (\\widehat{DAB} + \\widehat{EAC}) = %s^\\circ - %s^\\circ = %s^\\circ$.\n'
            '\\end{enumEX}'
        ) % (
            bang_tom_tat,
            bc,
            goc_a, 180 - goc_a,
            180 - goc_a,
            goc_a, 180 - goc_a, goc_dae
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
