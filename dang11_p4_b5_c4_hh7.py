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

def bt_dang11_p4_b5_c4_hh7(self):
    # Dạng 11: Tìm số đo góc trong cấu hình tam giác cân lồng nhau
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        bc = random.randint(4, 12)

        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (2.8,0);\n'
            '\\coordinate (A) at (1.4,4.3);\n'
            '\\coordinate (D) at (1.93,2.65);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(D);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[right] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Tam giác cân} & \\textbf{Góc ở đáy} & \\textbf{Góc ngoài / Tổng góc} \\\\ \\hline\n'
            '$\\triangle ABD$ cân tại $D$ & $\\widehat{ABD} = \\widehat{A} = x$ & $\\widehat{BDC} = \\widehat{A} + \\widehat{ABD} = 2x$ \\\\ \\hline\n'
            '$\\triangle BCD$ cân tại $B$ & $\\widehat{BCD} = \\widehat{BDC} = 2x$ & $\\widehat{ABC} = \\widehat{ACB} = 2x$ \\\\ \\hline\n'
            '$\\triangle ABC$ cân tại $A$ & $x + 2x + 2x = 180^\\circ$ & $x = 36^\\circ \\Rightarrow \\widehat{B} = \\widehat{C} = 72^\\circ$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ cân tại $A$ có cạnh đáy $BC = %s\\text{ cm}$. Trên cạnh $AC$ lấy điểm $D$ sao cho $AD = BD = BC$.\\\\*\n'
            'a) Gọi số đo góc $BAC$ là $x$. Hãy biểu diễn số đo các góc $\\widehat{ABD}$, $\\widehat{BDC}$ và $\\widehat{ACB}$ theo $x$.\\\\*\n'
            'b) Tính số đo các góc của tam giác $ABC$ và chứng minh $BD$ là tia phân giác của góc $ABC$.\n%s'
        ) % (bc, tikz_hinh)

        loigiai = (
            '%s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $AD = BD$ nên tam giác $ABD$ cân tại $D$, suy ra $\\widehat{ABD} = \\widehat{BAD} = x$.\\\\*\n'
            'Xét $\\triangle ABD$ có $\\widehat{BDC}$ là góc ngoài tại đỉnh $D$ nên:\\\\*\n'
            '$\\widehat{BDC} = \\widehat{BAD} + \\widehat{ABD} = x + x = 2x$.\\\\*\n'
            'Vì $BD = BC$ nên tam giác $BCD$ cân tại $B$, suy ra $\\widehat{BCD} = \\widehat{BDC} = 2x$.\\\\*\n'
            'Vậy $\\widehat{ACB} = 2x$.\n'
            '\\item Vì tam giác $ABC$ cân tại $A$ nên $\\widehat{ABC} = \\widehat{ACB} = 2x$.\\\\*\n'
            'Xét $\\triangle ABC$ có tổng ba góc bằng $180^\\circ$, ta có:\\\\*\n'
            '$\\widehat{BAC} + \\widehat{ABC} + \\widehat{ACB} = 180^\\circ \\Rightarrow x + 2x + 2x = 180^\\circ \\Rightarrow 5x = 180^\\circ \\Rightarrow x = 36^\\circ$.\\\\*\n'
            'Vậy các góc của tam giác $ABC$ là: $\\widehat{A} = 36^\\circ$ và $\\widehat{B} = \\widehat{C} = 2 \\cdot 36^\\circ = 72^\\circ$.\\\\*\n'
            'Ta có $\\widehat{ABD} = 36^\\circ = \\frac{1}{2} \\cdot 72^\\circ = \\frac{1}{2}\\widehat{ABC}$, mà tia $BD$ nằm giữa hai tia $BA$ và $BC$ nên $BD$ là tia phân giác của góc $ABC$.\n'
            '\\end{enumEX}'
        ) % bang_tom_tat

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
