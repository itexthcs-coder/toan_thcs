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


def bt_dang8_p4_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'H', 'M'], 5)
    pA, pB, pH, pM, pC = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.5,2.6);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (H) at (1.5,0);\n'
        '\\coordinate (M) at (3.0,0);\n'
        '\\coordinate (C) at (4.8,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt] (A)--(H);\n'
        '\\draw[line width=1pt] (A)--(M);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (H) circle (1pt) node[below] {$%s$};\n'
        '\\fill (M) circle (1pt) node[below] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pH, pM, pC)
    noidungcauhoi = (
        'Quan sát tam giác $%s%s%s$ với hai điểm $%s, %s$ theo thứ tự nằm giữa $%s$ và $%s$ như hình vẽ dưới đây:\\\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Viết đầy đủ tên các góc có đỉnh là $%s$ và các góc có đỉnh là $%s$ (kể cả góc bẹt).\n'
        '\\item Trong ba góc của tam giác $%s%s%s$, hai điểm $%s$ và $%s$ là điểm trong của góc nào và không là điểm trong của những góc nào? Ngoài ra, $%s$ còn là điểm trong của góc nào khác đỉnh $%s$ không?\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pH, pM, pB, pC, tikz, pA, pM, pA, pB, pC, pH, pM, pH, pA)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item - Có $6$ góc có đỉnh $%s$ là: $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.\\\\\n'
        '- Có $3$ góc có đỉnh $%s$ (kể cả góc bẹt) là: $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và góc bẹt $\\widehat{%s%s%s}$.\n'
        '\\item Trong ba góc của tam giác $%s%s%s$:\\\\\n'
        '- Hai điểm $%s$ và $%s$ đều nằm giữa hai điểm $%s, %s$ thuộc hai cạnh $%s%s, %s%s$ nên đều là điểm trong của góc $\\widehat{%s%s%s}$.\\\\\n'
        '- Vì $%s, %s$ cùng nằm trên cạnh $%s%s$ nên chúng không phải là điểm trong của hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.\\\\\n'
        'Ngoài ra, vì $%s$ nằm giữa $%s$ và $%s$ nên điểm $%s$ còn là điểm trong của góc $\\widehat{%s%s%s}$ (có đỉnh $%s$).\n'
        '\\end{enumEX}'
    ) % (pA, pB, pA, pH, pH, pA, pM, pM, pA, pC, pB, pA, pM, pH, pA, pC, pB, pA, pC, pM, pB, pM, pA, pA, pM, pC, pB, pM, pC, pA, pB, pC, pH, pM, pB, pC, pA, pB, pA, pC, pB, pA, pC, pH, pM, pB, pC, pA, pB, pC, pB, pC, pA, pH, pB, pM, pH, pB, pA, pM, pA)
    return _p4_wrap(noidungcauhoi, loigiai)
