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
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang18_p4_b2_c8_hh6(self):
    a = random.choice([4, 5, 6, 7])
    b = random.choice([3, 4, 5, 6])
    d = random.choice([5, 6, 8, 10])
    total_pts = a + b + 1
    total_rays = 2 * total_pts
    pairs_opp = a * b
    total_intervals = a + b
    total_len = total_intervals * d
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A2) at (0.8,0);\n'
        '\\coordinate (A1) at (2.0,0);\n'
        '\\coordinate (O) at (3.2,0);\n'
        '\\coordinate (B1) at (4.4,0);\n'
        '\\coordinate (B2) at (5.6,0);\n'
        '\\draw[line width=1pt] (0,0)--(6.4,0);\n'
        '\\fill (A2) circle (1pt) node[below] {$A_2$};\n'
        '\\fill (A1) circle (1pt) node[below] {$A_1$};\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\fill (B1) circle (1pt) node[below] {$B_1$};\n'
        '\\fill (B2) circle (1pt) node[below] {$B_2$};\n'
        '\\node[left] at (0,0) {$x$};\n'
        '\\node[right] at (6.4,0) {$y$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Dọc theo một mép đường thẳng $xy$ có đặt một cột mốc chính $O$. Trên tia $Ox$ người ta cắm $%d$ cọc tiêu $A_1, A_2, \\dots, A_{%d}$ theo thứ tự xa dần $O$; trên tia $Oy$ cắm $%d$ cọc tiêu $B_1, B_2, \\dots, B_{%d}$ theo thứ tự xa dần $O$ (hình vẽ minh họa các cọc gần $O$). Biết hai cọc tiêu liên tiếp trên đường thẳng $xy$ (tính cả $O$) cách đều nhau $%d\\text{ m}$.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao hai cọc $A_1$ và $B_1$ nằm khác phía đối với mốc $O$, còn hai cọc $A_1$ và $A_{%d}$ nằm cùng phía đối với mốc $O$. Hai tia $A_1O$ và $A_1B_1$ có trùng nhau không?\n'
        '\\item Tính tổng số tia phân biệt dọc theo mép đường $xy$ có gốc tại một trong các cọc (kể cả mốc $O$), số cặp cọc tiêu mà mốc $O$ nằm giữa chúng, và chiều dài dây căng thẳng nối từ cọc $A_{%d}$ qua mốc $O$ tới cọc $B_{%d}$.\n'
        '\\end{enumEX}'
    ) % (a, a, b, b, d, tikz, a, a, b)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $Ox$ và $Oy$ là hai tia đối nhau gốc $O$, mà $A_1$ thuộc tia $Ox$ ($A_1 \\ne O$) còn $B_1$ thuộc tia $Oy$ ($B_1 \\ne O$) nên $O$ nằm giữa $A_1$ và $B_1$, tức là $A_1$ và $B_1$ nằm khác phía đối với mốc $O$.\\\\\n'
        'Hai cọc $A_1$ và $A_{%d}$ cùng nằm trên tia $Ox$ (khác $O$) nên chúng nằm cùng phía đối với mốc $O$.\\\\\n'
        'Vì $O$ nằm giữa $A_1$ và $B_1$ nên $O$ và $B_1$ nằm cùng phía đối với $A_1$ (đều nằm trên tia $A_1 y$). Do đó hai tia $A_1O$ và $A_1B_1$ trùng nhau.\n'
        '\\item Tổng số điểm trên đường thẳng $xy$ (gồm các cọc và mốc $O$) là: $%d + %d + 1 = %d$ (điểm).\\\\\n'
        '- Mỗi điểm là gốc của $2$ tia đối nhau trên $xy$, nên tổng số tia phân biệt là: $2 \\cdot %d = %d$ (tia).\\\\\n'
        '- Số cặp cọc tiêu mà mốc $O$ nằm giữa chúng là: $%d \\cdot %d = %d$ (cặp).\\\\\n'
        '- Từ cọc $A_{%d}$ tới mốc $O$ có $%d$ khoảng cách đều, từ mốc $O$ tới cọc $B_{%d}$ có $%d$ khoảng cách đều, nên tổng cộng có $%d + %d = %d$ khoảng cách đều, mỗi khoảng dài $%d\\text{ m}$.\\\\\n'
        'Vậy chiều dài dây căng thẳng từ $A_{%d}$ tới $B_{%d}$ là: $%d \\cdot %d = %d\\text{ (m)}$.\n'
        '\\end{enumEX}'
    ) % (a, a, b, total_pts, total_pts, total_rays, a, b, pairs_opp, a, a, b, b, a, b, total_intervals, d, a, b, total_intervals, d, total_len)
    return _p4_wrap(noidungcauhoi, loigiai)
