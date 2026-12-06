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
from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import time
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang10_p4_b2_c3_hh7(self):
    # Dạng 10: Chứng minh hai đường thẳng không song song bằng phản chứng/tính toán
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ratios = [(2, 3, 72), (1, 2, 60), (1, 3, 45), (2, 7, 40)]
        p, q, ang_E1 = random.choice(ratios)
        ang_F1 = ang_E1 + random.choice([3, 5, 7, 10])
        sum_pq = p + q
        
        noidungcauhoi = ('''Cho đường thẳng $d$ cắt hai đường thẳng $m$ và $n$ tại $E$ và $F$. Một góc nhọn tại đỉnh $E$ có số đo bằng $\\dfrac{%s}{%s}$ góc kề bù với nó. Góc đồng vị với góc nhọn đó tại đỉnh $F$ có số đo bằng $%s^{\\circ}$. Hai đường thẳng $m$ và $n$ có song song với nhau không? Giải thích bằng lập luận toán học.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (E) at (2.2,2.5);
\\coordinate (F) at (3.2,0.8);
\\draw[line width=1pt] (0,2.5)--(5.5,2.5) node[right] {$m$};
\\draw[line width=1pt] (0,0.6)--(5.5,1.0) node[right] {$n$};
\\draw[line width=1pt] (1.6,3.5)--(3.8,-0.2) node[right] {$d$};
\\fill (E) circle (1pt) node[above right] {$E$};
\\fill (F) circle (1pt) node[below left] {$F$};
\\end{tikzpicture}
\\end{center}''' % (p, q, ang_F1))
        
        loigiai = ('''Gọi số đo góc nhọn tại đỉnh $E$ là $\\widehat{E_1}$ và góc kề bù với nó là $\\widehat{E_2}$.\\\\
Vì $\\widehat{E_1}$ và $\\widehat{E_2}$ là hai góc kề bù nên $\\widehat{E_1} + \\widehat{E_2} = 180^{\\circ}$.\\\\
Theo đề bài, $\\widehat{E_1} = \\dfrac{%s}{%s} \\widehat{E_2} \\Rightarrow \\dfrac{\\widehat{E_1}}{%s} = \\dfrac{\\widehat{E_2}}{%s}$.\\\\
Áp dụng tính chất của dãy tỉ số bằng nhau, ta có:\\\\
$\\dfrac{\\widehat{E_1}}{%s} = \\dfrac{\\widehat{E_2}}{%s} = \\dfrac{\\widehat{E_1} + \\widehat{E_2}}{%s + %s} = \\dfrac{180^{\\circ}}{%s} = %s^{\\circ}$.\\\\
Suy ra $\\widehat{E_1} = %s \\cdot %s^{\\circ} = %s^{\\circ}$.\\\\
Gọi $\\widehat{F_1}$ là góc đồng vị với góc $\\widehat{E_1}$ tại đỉnh $F$, theo giả thiết ta có $\\widehat{F_1} = %s^{\\circ}$.\\\\
Vì $\\widehat{E_1} \\neq \\widehat{F_1}$ ($%s^{\\circ} \\neq %s^{\\circ}$), tức là cặp góc đồng vị không bằng nhau (nếu $m // n$ thì cặp góc đồng vị phải bằng nhau).\\\\
Vậy hai đường thẳng $m$ và $n$ không song song với nhau.'''
                   % (p, q, p, q, p, q, p, q, sum_pq, 180 // sum_pq, p, 180 // sum_pq, ang_E1, ang_F1, ang_E1, ang_F1))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
