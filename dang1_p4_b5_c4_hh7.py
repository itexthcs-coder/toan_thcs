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

def bt_dang1_p4_b5_c4_hh7(self):
    # Dạng 1: Tam giác cân có tia phân giác góc ngoài tại đỉnh song song với cạnh đáy
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        goc_day = random.choice([40, 45, 50, 55, 65, 70, 75])
        goc_dinh = 180 - 2 * goc_day
        goc_ngoai = 180 - goc_dinh
        canh_day = random.randint(4, 12)
        canh_ben = random.randint(canh_day // 2 + 2, canh_day + 6)

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (4,0);\n'
            '\\coordinate (A) at (2,2.6);\n'
            '\\coordinate (x) at (3.2,4.16);\n'
            '\\coordinate (y) at (5.5,2.6);\n'
            '\\coordinate (M) at (4.5,2.6);\n'
            '\\draw[line width=1pt] (B)--(A)--(C)--cycle (A)--(x) (A)--(y) (M)--(C);\n'
            '\\fill (A) circle (1pt) node[left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (M) circle (1pt) node[above] {$M$};\n'
            '\\node[above left] at (x) {$x$};\n'
            '\\node[right] at (y) {$y$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Yếu tố} & \\textbf{Tam giác $ABC$} & \\textbf{Tia phân giác ngoài $Ay$} \\\\ \\hline\n'
            'Giả thiết & Cân tại $A$, $BC = %s\\text{ cm}$, $\\widehat{B} = %s^\\circ$ & Tia $Ay$ phân giác $\\widehat{CAx}$, $AM = %s\\text{ cm}$ \\\\ \\hline\n'
            'Kết luận & $\\widehat{A} = %s^\\circ$, $\\widehat{C} = %s^\\circ$ & $Ay // BC$ và $\\triangle AMC = \\triangle BCA$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (canh_day, goc_day, canh_day, goc_dinh, goc_day)

        noidungcauhoi = (
            'Cho tam giác $ABC$ cân tại $A$ có cạnh đáy $BC = %s\\text{ cm}$, cạnh bên $AB = %s\\text{ cm}$ và $\\widehat{B} = %s^\\circ$. '
            'Vẽ tia $Ax$ là tia đối của tia $AB$ và tia $Ay$ là tia phân giác của góc $CAx$.\\\\*\n'
            'a) Tính số đo $\\widehat{C}$, $\\widehat{BAC}$ và $\\widehat{CAx}$, từ đó chứng minh rằng $Ay // BC$.\\\\*\n'
            'b) Trên tia $Ay$ lấy điểm $M$ sao cho $AM = %s\\text{ cm}$. Chứng minh rằng $\\triangle AMC = \\triangle BCA$ và tính độ dài đoạn thẳng $MC$.\n%s'
        ) % (canh_day, canh_ben, goc_day, canh_day, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì tam giác $ABC$ cân tại $A$ nên hai góc ở đáy bằng nhau: $\\widehat{C} = \\widehat{B} = %s^\\circ$.\\\\*\n'
            'Xét $\\triangle ABC$ có tổng ba góc bằng $180^\\circ$, suy ra:\\\\*\n'
            '$\\widehat{BAC} = 180^\\circ - (\\widehat{B} + \\widehat{C}) = 180^\\circ - (%s^\\circ + %s^\\circ) = %s^\\circ$.\\\\*\n'
            'Vì $\\widehat{CAx}$ và $\\widehat{BAC}$ là hai góc kề bù nên:\\\\*\n'
            '$\\widehat{CAx} = 180^\\circ - \\widehat{BAC} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\*\n'
            'Vì tia $Ay$ là tia phân giác của $\\widehat{CAx}$ nên:\\\\*\n'
            '$\\widehat{CAy} = \\widehat{xAy} = \\frac{\\widehat{CAx}}{2} = \\frac{%s^\\circ}{2} = %s^\\circ$.\\\\*\n'
            'Ta thấy $\\widehat{CAy} = \\widehat{ACB} = %s^\\circ$, mà hai góc này ở vị trí so le trong nên $Ay // BC$.\n'
            '\\item Vì $M$ thuộc tia $Ay$ nên $\\widehat{MAC} = \\widehat{CAy} = %s^\\circ$.\\\\*\n'
            'Xét $\\triangle AMC$ và $\\triangle BCA$ có:\\\\*\n'
            '- $AM = BC = %s\\text{ cm}$ (theo giả thiết);\\\\*\n'
            '- $\\widehat{MAC} = \\widehat{CBA} = %s^\\circ$ (chứng minh trên);\\\\*\n'
            '- $AC = BA = %s\\text{ cm}$ (do $\\triangle ABC$ cân tại $A$).\\\\*\n'
            'Vậy $\\triangle AMC = \\triangle BCA$ (c.g.c).\\\\*\n'
            'Suy ra $MC = CA = %s\\text{ cm}$ (hai cạnh tương ứng).\n'
            '\\end{enumEX}'
        ) % (
            bang_tom_tat,
            goc_day, goc_day, goc_day, goc_dinh,
            goc_dinh, goc_ngoai,
            goc_ngoai, goc_day, goc_day,
            goc_day, canh_day, goc_day, canh_ben, canh_ben
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
