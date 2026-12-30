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


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang2_p4_b4_c8_hh6(self):
    pts = random.sample(['M', 'N', 'K', 'I', 'A', 'B'], 4)
    pM, pN, pK, pI = pts
    om = random.choice([4, 5, 6])
    on = om + random.choice([4, 6, 8])
    mn = om + on
    mk = mn // 2
    ok = on - mk
    oi = Decimal(str(ok)) / Decimal('2')
    s_oi = _fmt_dec(oi)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (N) at (0.8,0);\n'
        '\\coordinate (K) at (2.1,0);\n'
        '\\coordinate (I) at (2.75,0);\n'
        '\\coordinate (O) at (3.4,0);\n'
        '\\coordinate (M) at (4.9,0);\n'
        '\\draw[line width=1pt] (0,0)--(5.8,0);\n'
        '\\fill (N) circle (1pt) node[below] {$%s$};\n'
        '\\fill (K) circle (1pt) node[below] {$%s$};\n'
        '\\fill (I) circle (1pt) node[below] {$%s$};\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\fill (M) circle (1pt) node[below] {$%s$};\n'
        '\\node[left] at (0,0) {$n$};\n'
        '\\node[right] at (5.8,0) {$m$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pN, pK, pI, pM)
    noidungcauhoi = (
        'Cho hai tia đối nhau $Om$ và $On$. Lấy điểm $%s$ trên tia $Om$ sao cho $O%s = %d\\text{ cm}$ và điểm $%s$ trên tia $On$ sao cho $O%s = %d\\text{ cm}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vẽ hình và tính độ dài đoạn thẳng $%s%s$.\n'
        '\\item Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$. Tính độ dài các đoạn thẳng $%s%s$ và $O%s$, đồng thời giải thích $%s$ thuộc tia nào trong hai tia $Om$ và $On$.\n'
        '\\item Lấy điểm $%s$ là trung điểm của đoạn thẳng $O%s$. Tính độ dài đoạn thẳng $%s%s$.\n'
        '\\end{enumEX}'
    ) % (pM, pM, om, pN, pN, on, pM, pN, pK, pM, pN, pM, pK, pK, pK, pI, pK, pI, pN)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hình vẽ minh họa:\n%s\n'
        'Vì $%s$ thuộc tia $Om$ ($%s \\neq O$) và $%s$ thuộc tia đối $On$ ($%s \\neq O$) nên điểm $O$ nằm giữa $%s$ và $%s$.\\\n'
        'Suy ra $%s%s = O%s + O%s = %d + %d = %d\\text{ (cm)}$.\n'
        '\\item Vì $%s$ là trung điểm của đoạn thẳng $%s%s$ nên $%s%s = %s%s = \\dfrac{%d}{2} = %d\\text{ (cm)}$.\\\n'
        'Trên tia $O%s$ (tức tia $On$), vì $%s%s = %d\\text{ cm} < %d\\text{ cm} = O%s$ nên điểm $%s$ nằm giữa $O$ và $%s$, suy ra $%s$ thuộc tia $On$.\\\n'
        'Do đó $O%s = O%s - %s%s = %d - %d = %d\\text{ (cm)}$.\n'
        '\\item Vì $%s$ là trung điểm của đoạn thẳng $O%s$ nên $O%s = %s%s = \\dfrac{%d}{2} = %s\\text{ (cm)}$.\\\n'
        'Trên tia $On$, vì $%s$ nằm giữa $O$ và $%s$, còn $%s$ nằm giữa $O$ và $%s$ nên $%s$ nằm giữa $%s$ và $%s$.\\\n'
        'Vậy $%s%s = %s%s + %s%s = %s + %d = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}'
    ) % (tikz, pM, pM, pN, pN, pM, pN, pM, pN, pM, pN, om, on, mn, pK, pM, pN, pM, pK, pK, pN, mn, mk, pN, pK, pN, mk, on, pN, pK, pN, pK, pK, pN, pK, pN, on, mk, ok, pI, pK, pI, pI, pK, ok, s_oi, pK, pN, pI, pK, pK, pI, pN, pI, pN, pI, pK, pK, pN, s_oi, mk, _fmt_dec(oi + Decimal(str(mk))))
    return _p4_wrap(noidungcauhoi, loigiai)
