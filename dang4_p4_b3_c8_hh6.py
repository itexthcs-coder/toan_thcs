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
def bt_dang4_p4_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P'], 3)
    pA, pB, pC = pts
    ab_10 = random.choice([65, 75, 85, 92])
    bc_10 = random.choice([25, 32, 35, 42])
    ab_d = Decimal(str(ab_10)) / Decimal('10')
    bc_d = Decimal(str(bc_10)) / Decimal('10')
    ac1_d = ab_d - bc_d
    ac2_d = ab_d + bc_d
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,1.2)--(6.0,1.2);\n'
        '\\fill (1.0,1.2) circle (1pt) node[below] {$%s$};\n'
        '\\fill (2.9,1.2) circle (1pt) node[below] {$%s$};\n'
        '\\fill (4.2,1.2) circle (1pt) node[below] {$%s$};\n'
        '\\node[left] at (0,1.2) {TH1:};\n'
        '\\draw[line width=1pt] (0,0.2)--(6.0,0.2);\n'
        '\\fill (1.0,0.2) circle (1pt) node[below] {$%s$};\n'
        '\\fill (4.2,0.2) circle (1pt) node[below] {$%s$};\n'
        '\\fill (5.3,0.2) circle (1pt) node[below] {$%s$};\n'
        '\\node[left] at (0,0.2) {TH2:};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pC, pB, pA, pB, pC)
    noidungcauhoi = (
        'Cho đoạn thẳng $%s%s$ có độ dài bằng $%s\\text{ cm}$. Lấy điểm $%s$ nằm trên đường thẳng $%s%s$ sao cho $%s%s = %s\\text{ cm}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nêu hai trường hợp vị trí có thể xảy ra của điểm $%s$ và vẽ hình minh họa cho mỗi trường hợp.\n'
        '\\item Tính độ dài đoạn thẳng $%s%s$ trong mỗi trường hợp (theo đơn vị $\\text{cm}$).\n'
        '\\end{enumEX}'
    ) % (pA, pB, _fmt_dec(ab_d), pC, pA, pB, pB, pC, _fmt_dec(bc_d), pC, pA, pC)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $%s$ nằm trên đường thẳng $%s%s$ nên có hai trường hợp xảy ra:\n'
        '\\begin{itemize}\n'
        '\\item \\textbf{Trường hợp 1:} Điểm $%s$ nằm trên tia $%s%s$ (cùng phía với $%s$ đối với $%s$).\n'
        '\\item \\textbf{Trường hợp 2:} Điểm $%s$ nằm trên tia đối của tia $%s%s$ (khác phía với $%s$ đối với $%s$).\n'
        '\\end{itemize}\n'
        'Hình vẽ minh họa:\n%s\n'
        '\\item Tính độ dài đoạn thẳng $%s%s$:\n'
        '\\begin{itemize}\n'
        '\\item \\textbf{Trường hợp 1:} Trên tia $%s%s$, vì $%s%s < %s%s$ ($%s < %s$) nên điểm $%s$ nằm giữa $%s$ và $%s$.\\\\\n'
        'Suy ra $%s%s = %s%s - %s%s = %s - %s = %s\\text{ (cm)}$.\n'
        '\\item \\textbf{Trường hợp 2:} Vì $%s$ nằm trên tia đối của tia $%s%s$ nên điểm $%s$ nằm giữa $%s$ và $%s$.\\\\\n'
        'Suy ra $%s%s = %s%s + %s%s = %s + %s = %s\\text{ (cm)}$.\n'
        '\\end{itemize}\n'
        '\\end{enumEX}'
    ) % (pC, pA, pB, pC, pB, pA, pA, pB, pC, pB, pA, pA, pB, tikz, pA, pC, pB, pA, pB, pC, pB, pA, _fmt_dec(bc_d), _fmt_dec(ab_d), pC, pA, pB, pA, pC, pA, pB, pB, pC, _fmt_dec(ab_d), _fmt_dec(bc_d), _fmt_dec(ac1_d), pC, pB, pA, pB, pA, pC, pA, pC, pA, pB, pB, pC, _fmt_dec(ab_d), _fmt_dec(bc_d), _fmt_dec(ac2_d))
    return _p4_wrap(noidungcauhoi, loigiai)
