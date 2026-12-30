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


def bt_dang5_p4_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'I', 'K', 'P', 'M'], 5)
    pA, pB, pI, pK, pP = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(4.6,0) node[right] {$x$};\n'
        '\\draw[line width=1pt, ->] (O)--(-1.1,2.9) node[above left] {$y$};\n'
        '\\coordinate (A) at (3.2,0);\n'
        '\\coordinate (B) at (-0.65,1.72);\n'
        '\\coordinate (I) at (1.275,0.86);\n'
        '\\coordinate (K) at (-1.5,2.095);\n'
        '\\draw[line width=1pt] (4.3,-0.49)--(-2.1,2.36);\n'
        '\\fill (O) circle (1pt) node[below left] {$O$};\n'
        '\\fill (A) circle (1.2pt) node[below left] {$%s$};\n'
        '\\fill (B) circle (1.2pt) node[above right] {$%s$};\n'
        '\\fill (I) circle (1.2pt) node[above right] {$%s$};\n'
        '\\fill (K) circle (1.2pt) node[below left] {$%s$};\n'
        '\\fill (2.6,2.2) circle (1.2pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pI, pK, pP)
    noidungcauhoi = (
        'Cho góc $xOy$ (không phải góc bẹt), lấy $%s \\in Ox$ ($%s \\neq O$), $%s \\in Oy$ ($%s \\neq O$). Lấy điểm $%s$ thuộc đoạn thẳng $%s%s$ (khác $%s, %s$), điểm $%s$ thuộc đường thẳng $%s%s$ nhưng không thuộc đoạn thẳng $%s%s$, và điểm $%s$ ở vị trí như hình vẽ dưới đây:\\\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong các điểm $O, %s, %s, %s, %s, %s$, những điểm nào là điểm trong của góc $xOy$? Những điểm nào không là điểm trong của góc $xOy$? Giải thích.\n'
        '\\item Vẽ tia $O%s$. Hãy đọc tên các góc mới được tạo thành có chứa tia $O%s$ làm cạnh và cho biết điểm $%s$ có nằm trong góc $\\widehat{xO%s}$ hay không.\n'
        '\\end{enumEX}'
    ) % (pA, pA, pB, pB, pI, pA, pB, pA, pB, pK, pA, pB, pA, pB, pP, tikz, pA, pB, pI, pK, pP, pI, pI, pK, pI)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item - Điểm $%s$ nằm giữa $%s, %s$ trên hai cạnh $Ox, Oy$ nên $%s$ nằm trong góc $xOy$; điểm $%s$ nằm bên trong phần giới hạn bởi hai tia $Ox, Oy$ nên $%s$ cũng nằm trong góc $xOy$. Vậy có hai điểm trong là $%s$ và $%s$.\\\\\n'
        '- Ba điểm $O, %s, %s$ nằm trên hai cạnh $Ox, Oy$ nên không phải điểm trong; điểm $%s$ nằm ngoài đoạn thẳng $%s%s$ (về phía ngoài tia $Oy$) nên nằm ngoài góc $xOy$.\n'
        '\\item Khi vẽ tia $O%s$, ta có thêm hai góc mới nhận $O%s$ làm cạnh là $\\widehat{xO%s}$ và $\\widehat{%sOy}$.\\\\\n'
        'Vì điểm $%s$ nằm bên ngoài góc $xOy$ (phía ngoài tia $Oy$) nên điểm $%s$ càng không nằm trong góc $\\widehat{xO%s}$.\n'
        '\\end{enumEX}'
    ) % (pI, pA, pB, pI, pP, pP, pI, pP, pA, pB, pK, pA, pB, pI, pI, pI, pI, pK, pK, pI)
    return _p4_wrap(noidungcauhoi, loigiai)
