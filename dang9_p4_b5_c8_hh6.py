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


def bt_dang9_p4_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P', 'Q'], 7)
    pA, pB, pC, pM, pN, pP, pQ = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.8,2.8);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (2.0,1.0) circle (1.2pt) node[above] {$%s$};\n'
        '\\fill (2.4,0) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (2.1,-0.8) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (-0.6,1.6) circle (1.2pt) node[left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pM, pN, pP, pQ)
    noidungcauhoi = (
        'Cho ba điểm không thẳng hàng $%s, %s, %s$ và vẽ các đoạn thẳng $%s%s, %s%s, %s%s$ cùng bốn điểm $%s, %s, %s, %s$ như hình vẽ dưới đây:\\\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Mô tả phần hình phẳng chứa tất cả các điểm trong đồng thời của cả ba góc $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.\n'
        '\\item Xét từng điểm $%s, %s, %s, %s$ xem mỗi điểm nằm trong những góc nào trong ba góc kể trên của tam giác $%s%s%s$ và giải thích.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pA, pB, pB, pC, pC, pA, pM, pN, pP, pQ, tikz, pB, pA, pC, pA, pC, pB, pC, pB, pA, pM, pN, pP, pQ, pA, pB, pC)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Phần hình chứa tất cả các điểm trong của cả ba góc $\\widehat{%s%s%s}, \\widehat{%s%s%s}, \\widehat{%s%s%s}$ chính là phần nằm hoàn toàn bên trong tam giác $%s%s%s$ (không tính ba cạnh và ba đỉnh $%s, %s, %s$).\n'
        '\\item - Điểm $%s$ nằm hoàn toàn bên trong tam giác $%s%s%s$ nên là điểm trong của cả ba góc $\\widehat{%s%s%s}, \\widehat{%s%s%s}, \\widehat{%s%s%s}$.\\\\\n'
        '- Điểm $%s$ nằm giữa $%s$ và $%s$ trên cạnh $%s%s$ nên chỉ nằm trong góc $\\widehat{%s%s%s}$, không nằm trong $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.\\\\\n'
        '- Điểm $%s$ nằm giữa hai tia $%s%s, %s%s$ kéo dài (phía dưới cạnh $%s%s$) nên chỉ nằm trong góc $\\widehat{%s%s%s}$, không nằm trong $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.\\\\\n'
        '- Điểm $%s$ nằm phía ngoài cạnh $%s%s$ nên không nằm trong bất kì góc nào trong ba góc của tam giác.\n'
        '\\end{enumEX}'
    ) % (pB, pA, pC, pA, pC, pB, pC, pB, pA, pA, pB, pC, pA, pB, pC, pM, pA, pB, pC, pB, pA, pC, pA, pC, pB, pC, pB, pA, pN, pB, pC, pB, pC, pB, pA, pC, pA, pC, pB, pC, pB, pA, pP, pA, pB, pA, pC, pB, pC, pB, pA, pC, pA, pC, pB, pC, pB, pA, pQ, pA, pB)
    return _p4_wrap(noidungcauhoi, loigiai)
