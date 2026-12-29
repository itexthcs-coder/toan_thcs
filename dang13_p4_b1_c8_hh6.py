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
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang13_p4_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P'], 5)
    pA, pB, pC, pD, pE = pts
    pO = 'O'
    lines = random.sample(['a', 'b', 'c', 'd', 'm', 'n'], 5)
    la, lb, lc, ld, lm = lines
    tikz1 = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (2.8,2.2);\n'
        '\\coordinate (A) at (1.8,1.2);\n'
        '\\coordinate (B) at (0.8,0.2);\n'
        '\\coordinate (C) at (3.8,1.2);\n'
        '\\coordinate (D) at (4.8,0.2);\n'
        '\\coordinate (E) at (2.8,1.2);\n'
        '\\draw[line width=1pt] (0.4,-0.2)--(3.4,2.8) node[above right] {$%s$};\n'
        '\\draw[line width=1pt] (2.2,2.8)--(5.2,-0.2) node[below right] {$%s$};\n'
        '\\draw[line width=1pt] (0.6,1.2)--(5.0,1.2) node[right] {$%s$};\n'
        '\\fill (O) circle (1pt) node[above=3pt] {$%s$};\n'
        '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (E) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (la, lb, lc, pO, pA, pB, pC, pD, pE)
    tikz2 = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (2.8,2.2);\n'
        '\\coordinate (A) at (1.8,1.2);\n'
        '\\coordinate (B) at (0.8,0.2);\n'
        '\\coordinate (C) at (3.8,1.2);\n'
        '\\coordinate (D) at (4.8,0.2);\n'
        '\\coordinate (E) at (2.8,1.2);\n'
        '\\draw[line width=1pt] (0.4,-0.2)--(3.4,2.8) node[above right] {$%s$};\n'
        '\\draw[line width=1pt] (2.2,2.8)--(5.2,-0.2) node[below right] {$%s$};\n'
        '\\draw[line width=1pt] (0.6,1.2)--(5.0,1.2) node[right] {$%s$};\n'
        '\\draw[line width=1pt, dashed] (0.2,-0.1)--(3.8,1.7) node[above right] {$%s$};\n'
        '\\draw[line width=1pt, dashed] (1.8,1.7) node[above left] {$%s$} --(5.4,-0.1);\n'
        '\\fill (O) circle (1pt) node[above=3pt] {$%s$};\n'
        '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (E) circle (1pt) node[below=2pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (la, lb, lc, ld, lm, pO, pA, pB, pC, pD, pE)
    noidungcauhoi = (
        'Cho hình vẽ dưới đây gồm ba đường thẳng $%s, %s, %s$ và sáu điểm $%s, %s, %s, %s, %s, %s$.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê tất cả các bộ ba điểm thẳng hàng có trên hình và gọi tên mỗi đường thẳng $%s, %s, %s$ theo ít nhất hai cách bằng hai chữ cái in hoa.\n'
        '\\item Vẽ lại hình và vẽ thêm đường thẳng $%s$ đi qua $%s$ và $%s$, đường thẳng $%s$ đi qua $%s$ và $%s$. Hãy xác định giao điểm của từng cặp đường thẳng $(%s, %s)$, $(%s, %s)$ và $(%s, %s)$.\n'
        '\\end{enumEX}'
    ) % (la, lb, lc, pO, pA, pB, pC, pD, pE, tikz1, la, lb, lc, ld, pB, pE, lm, pD, pE, ld, lm, ld, la, lm, lc)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Có $3$ bộ ba điểm thẳng hàng trên hình là: $(%s, %s, %s)$, $(%s, %s, %s)$ và $(%s, %s, %s)$.\\\\\n'
        'Cách gọi tên các đường thẳng bằng hai chữ cái in hoa:\\\\\n'
        '- Đường thẳng $%s$: $%s%s$, $%s%s$ (hoặc $%s%s$).\\\\\n'
        '- Đường thẳng $%s$: $%s%s$, $%s%s$ (hoặc $%s%s$).\\\\\n'
        '- Đường thẳng $%s$: $%s%s$, $%s%s$ (hoặc $%s%s$).\n'
        '\\item Hình vẽ bổ sung đường thẳng $%s$ (qua $%s, %s$) và $%s$ (qua $%s, %s$):\\\\\n%s\n'
        '- Đường thẳng $%s$ và $%s$ cắt nhau tại điểm chung duy nhất là $%s$.\\\\\n'
        '- Đường thẳng $%s$ và $%s$ cắt nhau tại điểm $%s$.\\\\\n'
        '- Đường thẳng $%s$ và $%s$ cắt nhau tại điểm $%s$.\n'
        '\\end{enumEX}'
    ) % (pO, pA, pB, pO, pC, pD, pA, pE, pC, la, pO, pA, pA, pB, pO, pB, lb, pO, pC, pC, pD, pO, pD, lc, pA, pE, pE, pC, pA, pC, ld, pB, pE, lm, pD, pE, tikz2, ld, lm, pE, ld, la, pB, lm, lc, pE)
    return _p4_wrap(noidungcauhoi, loigiai)
